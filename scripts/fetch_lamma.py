#!/usr/bin/env python3
"""
Aggiorna data/lamma.json con il testo dei bollettini meteo del Consorzio LaMMA, per il riquadro
«Bollettino» della home (sezione «Previsione per i comuni").

Fonti (pagine HTML, licenza CC BY: si riusano citando il LaMMA):
  Toscana   https://www.lamma.toscana.it/meteo/bollettini-meteo/toscana
            schede "oggi", "domani", "dopodomani", "tendenza" e "tendenza2" (domenica-lunedì):
            <div class="title_day">Previsioni per Venerdì 27 Novembre</div>, aggiornamento e
            <div id="previsione-domani"><p>cielo <br> <strong>Venti:</strong> … <strong>Temperature:</strong> …</p>
  Montagna  https://www.lamma.toscana.it/meteo/bollettini-meteo/montagna
            scheda <div id="div-app_fi"> «Appennino Mugello e Casentino»: per ogni giorno un
            <h3>Previsione per …</h3>, il testo (stato del cielo, venti, temperature, fenomeni rilevanti)
            e le tabelle di mattina/pomeriggio/sera con zero termico e quota neve.

I testi si riportano come sono, senza riscriverli; i mari non servono. Il LaMMA non pubblica questi
bollettini in un formato dati: se la pagina cambia e non si riconosce più, il file non viene
sovrascritto e la home, quando il bollettino diventa vecchio, nasconde il riquadro.

Scrive data/lamma.json:
  {"agg","fonte","link":{toscana,montagna},
   "toscana":{"agg","giorni":[{"data","cielo","venti","temperature"}]},
   "montagna":{"zona","agg","giorni":[{"data","cielo","venti","temperature","fenomeni","zero":[min,max],"neve":[min,max]}]}}
"""
import datetime as dt, html, json, os, re, sys, urllib.request

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(HERE, "data", "lamma.json")
URL_T = "https://www.lamma.toscana.it/meteo/bollettini-meteo/toscana"
URL_M = "https://www.lamma.toscana.it/meteo/bollettini-meteo/montagna"
SCHEDE = ["oggi", "domani", "dopodomani", "tendenza", "tendenza2"]
MESI = ["gennaio", "febbraio", "marzo", "aprile", "maggio", "giugno", "luglio", "agosto",
        "settembre", "ottobre", "novembre", "dicembre"]


def scarica(url):
    req = urllib.request.Request(url, headers={"User-Agent": "mugello-meteoeclima (github.com/lucavarlani-max)"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read().decode("utf-8", "replace")


def testo(s):
    """Da frammento HTML a testo su una riga."""
    s = re.sub(r"<[^>]+>", " ", s)
    return re.sub(r"\s+", " ", html.unescape(s)).strip()


def data_da(titolo, rif):
    """«Venerdì 27 Novembre» o «Domenica 29» -> data ISO, la prima con quel giorno da rif-1 in avanti."""
    m = re.search(r"(\d{1,2})(?:\s+([a-zà]+))?", titolo.lower().split("per", 1)[-1])
    if not m:
        return None
    g = int(m.group(1))
    mese = MESI.index(m.group(2)) + 1 if m.group(2) in MESI else None
    for k in range(-1, 10):
        d = rif + dt.timedelta(days=k)
        if d.day == g and (mese is None or d.month == mese):
            return d.isoformat()
    return None


def ora_agg(s):
    """«Aggiornato Giovedì 26 Novembre 2026  15:13» / «Aggiornato giovedì 26 novembre, ore 09:23» -> ISO locale."""
    m = re.search(r"(\d{1,2})\s+([a-zà]+)(?:\s+(\d{4}))?,?\s*(?:ore\s*)?(\d{1,2}):(\d{2})", s.lower())
    if not m or m.group(2) not in MESI:
        return None
    anno = int(m.group(3)) if m.group(3) else dt.date.today().year
    return dt.datetime(anno, MESI.index(m.group(2)) + 1, int(m.group(1)), int(m.group(4)), int(m.group(5))).isoformat(timespec="minutes")


def parti(t, etichette):
    """Divide «cielo Venti: … Temperature: …» nelle parti indicate (in minuscolo come chiavi)."""
    pos = sorted((m.start(), m.end(), e) for e in etichette for m in [re.search(r"\b%s:" % e, t, re.I)] if m)
    out = {"cielo": (t[:pos[0][0]] if pos else t).strip(" .") + "."}
    for i, (a, b, e) in enumerate(pos):
        fine = pos[i + 1][0] if i + 1 < len(pos) else len(t)
        v = t[b:fine].strip(" .")
        if v:
            out[e.lower().split()[0]] = v + "."
    return out


def toscana(h):
    giorni, aggs = [], []
    oggi = dt.date.today()
    for sc in SCHEDE:
        m = re.search(r'id="previsione-%s"[^>]*>(.*?)</div>' % sc, h, re.S)
        if not m:
            continue
        prima = h[:m.start()]
        tit = re.findall(r'class="title_day"[^>]*>([^<]*)<', prima)
        agg = re.findall(r"Aggiornato[^<]*", prima)
        if not tit:
            continue
        d = data_da(html.unescape(tit[-1]), oggi)
        p = parti(testo(m.group(1)), ["Venti", "Mari", "Temperature"])
        if not d or len(p["cielo"]) < 5:
            continue
        p.pop("mari", None)
        giorni.append(dict(data=d, **p))
        if agg:
            aggs.append(ora_agg(html.unescape(agg[-1])))
    if not giorni:
        raise ValueError("bollettino Toscana: nessuna scheda riconosciuta")
    giorni.sort(key=lambda g: g["data"])
    return {"agg": max(a for a in aggs if a) if any(aggs) else None, "giorni": giorni}


def montagna(h):
    i = h.find('id="div-app_fi"')
    if i < 0:
        raise ValueError("bollettino montagna: scheda Appennino Mugello non trovata")
    j = h.find('class="tab-pane', i + 20)
    s = h[i:j if j > 0 else len(h)]
    zona = testo((re.search(r"<h2[^>]*>(.*?)</h2>", s, re.S) or [None, ""])[1]).replace("Bollettino montagna:", "").strip()
    agg = re.search(r'id="aggiornamento_app_fi"[^>]*>([^<]*)<', s)
    oggi = dt.date.today()
    blocchi = re.split(r"<h3[^>]*>", s)[1:]
    giorni = []
    for b in blocchi:
        tit = testo(b.split("</h3>", 1)[0])
        d = data_da(tit, oggi)
        t = re.search(r'id="testo_F_\d+_M"[^>]*>(.*?)</div>', b, re.S)
        if not d or not t:
            continue
        p = parti(testo(t.group(1)).replace("stato del cielo e fenomeni:", "").strip(),
                  ["venti", "temperature", "fenomeni rilevanti"])
        z = [int(x) for x in re.findall(r"Zero termico:</strong>\s*(\d+)\s*m", b)]
        n = [int(x) for x in re.findall(r"Quota neve:</strong>\s*(\d+)\s*m", b)]
        g = {"data": d, "cielo": p["cielo"], "venti": p.get("venti"), "temperature": p.get("temperature"),
             "fenomeni": p.get("fenomeni")}
        if z:
            g["zero"] = [min(z), max(z)]
        if n:
            g["neve"] = [min(n), max(n)]
        if g["fenomeni"] and g["fenomeni"].lower().startswith("nessun"):
            g["fenomeni"] = None
        giorni.append({k: v for k, v in g.items() if v})
    if not giorni:
        raise ValueError("bollettino montagna: nessun giorno riconosciuto")
    return {"zona": zona or "Appennino Mugello e Casentino",
            "agg": ora_agg(html.unescape(agg.group(1))) if agg else None, "giorni": giorni}


def main():
    out = {"agg": dt.datetime.now(dt.timezone.utc).isoformat(timespec="minutes"),
           "fonte": "Consorzio LaMMA (licenza CC BY)", "link": {"toscana": URL_T, "montagna": URL_M}}
    try:
        out["toscana"] = toscana(scarica(URL_T))
    except Exception as e:
        print("lamma: Toscana non letto:", e, file=sys.stderr)
    try:
        out["montagna"] = montagna(scarica(URL_M))
    except Exception as e:
        print("lamma: montagna non letto:", e, file=sys.stderr)
    if "toscana" not in out:
        print("lamma: file non aggiornato", file=sys.stderr)
        return
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
        f.write("\n")
    print("lamma: Toscana %d giorni (agg. %s), montagna %d giorni" % (
        len(out["toscana"]["giorni"]), out["toscana"]["agg"], len(out.get("montagna", {}).get("giorni", []))), file=sys.stderr)


if __name__ == "__main__":
    main()
