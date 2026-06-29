import streamlit as st
from modules.sheets import personeller, izin_gonder
from datetime import datetime


def personel_ekrani():

    st.header("👤 Kişisel Giriş")

    df = personeller()

    df = df.fillna("")

    personel = st.selectbox(
        "Ad Soyad",
        df["Ad Soyad"].tolist()
    )

    bilgi = df[df["Ad Soyad"] == personel].iloc[0]

    col1, col2 = st.columns(2)

    with col1:

        st.text_input(
            "TC No",
            str(bilgi["TC No"]),
            disabled=True
        )

        st.text_input(
            "Branş",
            bilgi["Branş"],
            disabled=True
        )

    with col2:

        telefon = ""

        if "Telefon" in df.columns:
            telefon = str(bilgi["Telefon"])

        st.text_input(
            "Telefon",
            telefon,
            disabled=True
        )

        st.text_input(
            "İşe Giriş Tarihi",
            str(bilgi["İşe Giriş Tarihi"]),
            disabled=True
        )

    st.divider()

    st.subheader("📅 İzin Talep Formu")

    izin_turu = st.selectbox(
        "İzin Türü",
        [
            "Yıllık İzin",
            "Mazeret İzni",
            "Sağlık Raporu",
            "Saatlik İzin",
            "Ücretsiz İzin",
            "Evlilik İzni",
            "Vefat İzni",
            "Babalık İzni",
            "Eğitim",
            "Geç Kalma"
        ]
    )

    sure = st.radio(
        "Süre",
        [
            "Tam Gün",
            "Saatlik"
        ],
        horizontal=True
    )

    baslangic = st.date_input("Başlangıç Tarihi")

    bitis = st.date_input("İşe Dönüş Tarihi")

    aciklama = st.text_area("Açıklama")

    if st.button("📨 İzin Talebini Gönder", use_container_width=True):

        veri = {
            "Tarih": datetime.now().strftime("%d.%m.%Y"),
            "TC No": str(bilgi["TC No"]),
            "Ad Soyad": personel,
            "Branş": bilgi["Branş"],
            "Tür": izin_turu,
            "Süre": sure,
            "Başlangıç": baslangic.strftime("%d.%m.%Y"),
            "Dönüş": bitis.strftime("%d.%m.%Y"),
            "Açıklama": aciklama,
            "Durum": "Onay Bekliyor"
        }

        if izin_gonder(veri):

            st.success("✅ İzin talebi başarıyla gönderildi.")

        else:

            st.error("Kayıt gönderilemedi.")