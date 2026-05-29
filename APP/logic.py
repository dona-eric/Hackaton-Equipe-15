import pandas as pd
import streamlit as st
from collections import Counter
from datetime import datetime
from constants import CAMEO, THEMES, PAYS_FLAGS, ZONES_DEF

def classifier_pays(url):
    if not isinstance(url, str): return "Autre"
    u = url.lower()
    if any(x in u for x in [".ng","naija","nigerian"]): return "Nigeria"
    if any(x in u for x in [".bj","benin24","beninwebtv"]): return "Bénin"
    if any(x in u for x in [".fr","rfi","lemonde","france24"]): return "France"
    if any(x in u for x in ["bbc",".co.uk"]): return "UK"
    if "reuters" in u: return "Reuters"
    if "aljazeera" in u: return "Al Jazeera"
    if any(x in u for x in ["allafrica","africannews"]): return "Afrique"
    if any(x in u for x in ["cnn","washington","nytimes"]): return "USA"
    return "Autre"

def ton_court(t):
    if t <= -4: return "Très négatif","#C0392B"
    if t <= -2: return "Négatif","#E67E22"
    if t <=  0: return "Neutre","#8888AA"
    return "Positif","#27AE60"

def score_zone(zdf):
    if len(zdf) == 0: return 0
    t = (zdf["QuadClass"] >= 3).mean()
    g = abs(zdf["GoldsteinScale"].mean())
    n = min(len(zdf)/200, 1)
    return round(t*4 + g*0.3 + n*3, 1)

def niveau(s):
    if s >= 7: return "🔴","#C0392B","Situation tendue"
    if s >= 4: return "🟠","#E67E22","Vigilance"
    if s >= 2: return "🟡","#F1C40F","Activité normale"
    return "🟢","#27AE60","Situation calme"

@st.cache_data(ttl=900)
def tous_scores(_df):
    return {z: score_zone(
        _df[_df["ActionGeo_FullName"].str.contains(z,na=False,case=False)]
    ) for z in ZONES_DEF}

@st.cache_data(ttl=900)
def get_zone(_df, _dfm, _dfg, zone):
    zdf = _df[_df["ActionGeo_FullName"].str.contains(
        zone,na=False,case=False)].copy()
    s = score_zone(zdf)
    evts = []
    for _, r in zdf[zdf["SOURCEURL"].notna()].nlargest(5,"NumArticles").iterrows():
        code = str(r.get("EventRootCode","")).strip()
        em, tp, desc = CAMEO.get(code,("📌","Événement","Un événement a été signalé."))
        g = float(r.get("GoldsteinScale",0) or 0)
        url = str(r.get("SOURCEURL",""))
        src = url.split("/")[2].replace("www.","") if url.startswith("http") else ""
        try: date = pd.to_datetime(r["SQLDATE"]).strftime("%d %b")
        except: date = ""
        evts.append({"em":em,"tp":tp,"desc":desc,"g":g,"url":url,"src":src,
            "date":date,"color":"#C0392B" if g<-2 else "#E67E22" if g<1 else "#27AE60"})
    ids = zdf["GlobalEventID"].tolist()
    mz = _dfm[_dfm["GlobalEventID"].isin(ids)].copy()
    medias = []
    if len(mz):
        mz["pays"] = mz["MentionIdentifier"].apply(classifier_pays)
        tp_p = mz.groupby("pays").agg(
            nb=("MentionDocTone","count"),
            ton=("MentionDocTone","mean")
        ).sort_values("nb",ascending=False).head(5)
        mx = tp_p["nb"].max()
        for pays, row in tp_p.iterrows():
            txt_t, col = ton_court(row["ton"])
            fl, nm = PAYS_FLAGS.get(pays,("🌐",pays))
            medias.append({"fl":fl,"nm":nm,"pct":row["nb"]/mx*100,"txt":txt_t,"col":col})
    gz = _dfg[_dfg["Locations"].str.contains(zone,na=False,case=False)]
    th = []
    for t in gz["Themes"].dropna():
        for x in str(t).split(";"):
            if x.strip() in THEMES: th.append(THEMES[x.strip()])
    themes = [t for t,_ in Counter(th).most_common(5)]
    pers = []
    for p in gz["Persons"].dropna():
        for x in str(p).split(";"):
            x = x.strip().title()
            if x and len(x)>3: pers.append(x)
    top_pers = [p for p,_ in Counter(pers).most_common(4)]
    return {"s":s,"evts":evts,"medias":medias,"themes":themes,"pers":top_pers}

@st.cache_data(ttl=3600)
def generer_resume(_df):
    zones_act = []
    for zone in ZONES_DEF:
        zdf = _df[_df["ActionGeo_FullName"].str.contains(zone,na=False,case=False)]
        s = score_zone(zdf)
        if s >= 4:
            em, _, lbl = niveau(s)
            zones_act.append(f"{zone} ({lbl.lower()})")
    top_evts = _df.nlargest(3,"NumArticles")
    evts_txt = []
    for _, row in top_evts.iterrows():
        code = str(row.get("EventRootCode","")).strip()
        _, tp, desc = CAMEO.get(code,("","Événement","Un événement a été signalé."))
        zone_e = str(row.get("ActionGeo_FullName","le Bénin"))
        evts_txt.append(f"{tp} à {zone_e}. {desc}")
    zones_str = ", ".join(zones_act) if zones_act else "aucune zone particulière"
    evts_str  = " ".join(evts_txt[:2]) if evts_txt else ""
    return (f"Bonjour. Voici le rapport BENIN WATCH "
            f"du {datetime.now().strftime('%d %B %Y')}. "
            f"Zones à surveiller : {zones_str}. "
            f"Événements de la semaine : {evts_str} "
            f"Pour plus d'informations, consultez BENIN WATCH. "
            f"Restez informé, restez en sécurité.")

def build_zones_json(df, dfm, dfg, scores_dict):
    import json
    zones_json = {}
    for zone in ZONES_DEF:
        s = scores_dict.get(zone, 0)
        em, col, lbl = niveau(s)
        d = get_zone(df, dfm, dfg, zone)
        zones_json[zone] = {
            "score": s, "emoji": em, "color": col, "label": lbl,
            "desc": ZONES_DEF[zone]["desc"],
            "lat":  ZONES_DEF[zone]["lat"],
            "lon":  ZONES_DEF[zone]["lon"],
            "themes": d["themes"],
            "evts": [{"em":e["em"],"tp":e["tp"],"desc":e["desc"],
                      "date":e["date"],"src":e["src"],
                      "url":e["url"],"color":e["color"]}
                     for e in d["evts"]],
            "medias": [{"fl":m["fl"],"nm":m["nm"],"pct":m["pct"],
                        "txt":m["txt"],"col":m["col"]}
                       for m in d["medias"]],
            "pers": d["pers"],
        }
    return json.dumps(zones_json, ensure_ascii=False)
