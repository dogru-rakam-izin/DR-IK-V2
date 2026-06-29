import streamlit as st

st.set_page_config(
    page_title="Doğru Rakam İzin Sistemi",
    page_icon="📋",
    layout="wide"
)

st.title("📋 DOĞRU RAKAM İZİN SİSTEMİ")
st.write("SÜRÜM: V2")
st.write("Sistem hazırlanıyor...")

menu = st.sidebar.radio(
    "MENÜ",
    [
        "👤 Personel Girişi",
        "🔐 Yönetici Paneli"
    ]
)

from modules.personel import personel_ekrani

if menu == "👤 Personel Girişi":
    personel_ekrani()

else:
    st.header("Yönetici Paneli")