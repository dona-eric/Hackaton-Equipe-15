# ============================================================
# BENIN WATCH — app.py — Entrypoint principal (modulaire)
# ============================================================

import streamlit as st
from datetime import datetime

from data_loader import charger_donnees
from logic import tous_scores, generer_resume, build_zones_json
from audio import texte_vers_audio
from ui import get_html_template

# ── Configuration Streamlit ──────────────────────────────────
st.set_page_config(
    page_title="BENIN WATCH",
    page_icon="🇧🇯",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ── Session state ────────────────────────────────────────────
if "dark_mode" not in st.session_state:
    st.session_state.dark_mode = True
if "zone_active" not in st.session_state:
    st.session_state.zone_active = None
if "audio_lang" not in st.session_state:
    st.session_state.audio_lang = "fr"

# ── Thème (couleurs) ─────────────────────────────────────────
D    = st.session_state.dark_mode
bg   = "#080810" if D else "#F0F0F8"
card = "#0F0F1A" if D else "#FFFFFF"
c2   = "#13131A" if D else "#F0F0F5"
brd  = "#1A1A30" if D else "#DDDDEE"
txt  = "#CCCCDD" if D else "#1A1A2E"
txt2 = "#7777AA" if D else "#666688"
tile = ("https://{s}.basemaps.cartocdn.com/dark_all/{z}/{x}/{y}{r}.png"
        if D else
        "https://{s}.basemaps.cartocdn.com/light_all/{z}/{x}/{y}{r}.png")

# ── Chargement des données ───────────────────────────────────
df, dfm, dfg = charger_donnees()

# ── Calcul des scores & construction du JSON zones ──────────
scores       = tous_scores(df)
zones_json_str = build_zones_json(df, dfm, dfg, scores)

# ── Métadonnées pour l'UI ────────────────────────────────────
nb_a      = sum(1 for s in scores.values() if s >= 7)
date_str  = datetime.now().strftime('%d %B %Y · %H:%M')
mode_icon = "☀️" if D else "🌙"

# ── Rendu HTML principal (carte interactive) ─────────────────
html = get_html_template(
    bg=bg, card=card, c2=c2, brd=brd,
    txt=txt, txt2=txt2, tile=tile,
    date_str=date_str, mode_icon=mode_icon,
    nb_a=nb_a, zones_json_str=zones_json_str,
    D=D,
)
st.iframe(html, height=800)

# ── Gestion du toggle mode via postMessage JS ────────────────
st.markdown("""
<script>
window.addEventListener('message', function(e) {
    if (!e.data) return;
    try {
        const d = typeof e.data === 'string' ? JSON.parse(e.data) : e.data;
        if (d.type === 'toggle_mode') {
            window.location.reload();
        }
    } catch(err) {}
});
</script>
""", unsafe_allow_html=True)

# ── Section audio Streamlit ──────────────────────────────────
st.markdown("---")
st.markdown(
    f"<div style='font-size:12px;color:{txt2};margin-bottom:8px;'>"
    f"🎙️ Rapport audio — sélectionnez la langue et cliquez Générer "
    f"dans l'onglet Audio du panel</div>",
    unsafe_allow_html=True)

col1, col2, col3 = st.columns([2, 1, 1])
with col1:
    lang_sel = st.selectbox(
        "Langue",
        ["Français", "Yoruba", "Hausa"],
        label_visibility="collapsed"
    )
with col2:
    gen_audio = st.button("🎙️ Générer", use_container_width=True)

lang_map = {"Français": "fr", "Yoruba": "yo", "Hausa": "ha"}

if gen_audio:
    with st.spinner("Génération du rapport audio..."):
        texte = generer_resume(df)
        audio = texte_vers_audio(texte, lang_map[lang_sel])
    if audio:
        st.audio(audio, format="audio/mp3")
        st.download_button(
            "⬇️ Télécharger le rapport MP3",
            data=audio,
            file_name=f"benin_watch_{datetime.now().strftime('%Y%m%d')}.mp3",
            mime="audio/mp3",
            use_container_width=True
        )
    else:
        st.error("Génération audio indisponible. Vérifiez votre connexion.")