import streamlit as st
from pathlib import Path


def load_css(file_path: str) -> None:
    css = Path(file_path).read_text(encoding="utf-8")
    st.markdown(f"<style>{css}</style>", unsafe_allow_html=True)

st.set_page_config(page_title="Banqueo", page_icon=":material/account_balance:", layout="centered")

load_css(".streamlit/style.css")


# ---------- SECTION HERO ----------

col_hero, col_visuel = st.columns([1.35, 0.95], gap="large", vertical_alignment="center")

with col_hero:
    st.markdown('<span class="hero-badge">Application bancaire sécurisée</span>', unsafe_allow_html=True)
    st.markdown('<div class="hero-title">Banqueo</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="hero-subtitle">Pilotez vos comptes, vos clients et vos opérations financières en un seul endroit.</div>',
        unsafe_allow_html=True,
    )

    b1, b2 = st.columns(2)
    with b1:
        if st.button("Se connecter", icon=":material/login:", type="primary", use_container_width=True):
            st.switch_page("pages/Accueil.py")
    with b2:
        if st.button("Créer un compte", icon=":material/person_add:", use_container_width=True):
            st.switch_page("pages/Accueil.py")

with col_visuel:
    st.image("assets/images/credit-cards.jpg", use_container_width=True)



# ---------- SECTION PROFILS ----------

st.subheader("Un espace adapté à votre profil")

c1, c2 = st.columns(2, gap="medium")

with c1.container(border=True, height=230, key="card_clients_profil1"):
    st.markdown("#### :red[:material/badge:] Espace Gestionnaire")
    st.caption("Pour les conseillers et administrateurs d'agence")
    st.markdown("""
    - **Portefeuille clients** : création et suivi 
    - **Comptes** : gestion des plafonds
    - **Opérations** : dépôts et retraits 
    """)

with c2.container(border=True, height=230, key="card_clients_profil2"):
    st.markdown("#### :gray[:material/person:] Espace Client")
    st.caption("Pour les particuliers détenteurs d'un compte")
    st.markdown("""
    - **Vue d'ensemble** : consultation des soldes 
    - **Historique** : suivi des transactions
    - **Sécurité** : accès strictement personnel 
    """)

st.write("")
st.caption(":material/lock: Connexion chiffrée • Propulsé par FastAPI & Streamlit")

st.markdown('<div class="red-divider"></div>', unsafe_allow_html=True)


# ---------- FONCTIONNALITÉS ----------

st.subheader("Principales fonctionnalités")

f1, f2, f3 = st.columns(3, gap="medium")

with f1.container(border=True, height=135, key="card_clients_func1"):
    st.markdown(":red[:material/group: ] **Clients**")
    st.caption("Fiches détaillées et recherche rapide.")

with f2.container(border=True, height=135, key="card_clients_func2"):
    st.markdown(":gray[:material/cards_stack: ] **Comptes**")
    st.caption("Différents types et plafonds respectés.")

with f3.container(border=True, height=135, key="card_clients_func3"):
    st.markdown(":gray[:material/payments: ] **Opérations**")
    st.caption("Dépôts, retraits et historique complet.")

st.divider()
st.caption(":material/lock: Banqueo · Application de gestion bancaire sécurisée")