## """This is the app file"""

import sys
from pathlib import Path

# Lets "from src..." work when launched with streamlit
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import streamlit as st
from src.predict import route_ticket

st.set_page_config(page_title="Ticket routing", page_icon="🎫")
st.title("🎫 Automatic ticket classification and routing")

EXAMPLES = {
    "— choose an example —": "",
    "Wifi": "Le wifi est très lent depuis ce matin.",
    "Password": "J'ai oublié mon mot de passe.",
    "Printer": "L'imprimante ne imprime plus, bourrage papier.",
    "Email": "Outlook ne se synchronise plus.",
}
choice = st.selectbox("Examples", list(EXAMPLES))
text = st.text_area("Ticket text", value=EXAMPLES[choice], height=140)

if st.button("Analyze", type="primary") and text.strip():
    r = route_ticket(text)
    c1, c2 = st.columns(2)
    c1.metric("Category", r["categorie"])
    c2.metric("Routed to", r["equipe"])
    st.progress(min(r["confiance"], 1.0), text=f"Confidence: {r['confiance']:.0%}")
    if r["equipe"] == "File de tri manuel":
        st.warning("Low confidence: this ticket goes to manual triage.")