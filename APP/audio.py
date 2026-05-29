import streamlit as st
from gtts import gTTS
import io

@st.cache_data(ttl=3600)
def texte_vers_audio(texte, langue="fr"):
    try:
        tts = gTTS(text=texte, lang=langue, slow=False)
        buf = io.BytesIO()
        tts.write_to_fp(buf)
        buf.seek(0)
        return buf.read()
    except:
        return None
