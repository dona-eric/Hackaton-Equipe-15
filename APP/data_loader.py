import pandas as pd
import streamlit as st
from pathlib import Path

# Chemin absolu vers /data — fonctionne quel que soit le répertoire de lancement
DATA_DIR = Path(__file__).parent.parent / "data"

@st.cache_data(ttl=900)
def charger_donnees():
    df  = pd.read_csv(DATA_DIR / "gdelt_benin_2025_clean.csv", low_memory=False)
    dfm = pd.read_csv(DATA_DIR / "gdelt_benin_2025_mentions.csv", low_memory=False)
    dfg = pd.read_csv(DATA_DIR / "gdelt_benin_2025_gkg.csv", low_memory=False)
    for col in ["GoldsteinScale","AvgTone","NumArticles",
                "QuadClass","ActionGeo_Lat","ActionGeo_Long"]:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce")
    df["SQLDATE"]  = pd.to_datetime(df["SQLDATE"], errors="coerce")
    df["GlobalEventID"] = df["GlobalEventID"].astype(str)
    dfm["MentionDocTone"] = pd.to_numeric(dfm["MentionDocTone"], errors="coerce")
    dfm["GlobalEventID"]  = dfm["GlobalEventID"].astype(str)
    dfg["DATE"] = pd.to_datetime(dfg["DATE"], errors="coerce")
    return df, dfm, dfg
