import pandas as pd
import requests
import json

# Google Sheet ID
SHEET_ID = "1mRl0i0dB_dlZ1Vp94yTxAz-mHsF88UsjO7qwmawdqmc"

# Apps Script URL
SCRIPT_URL = "https://script.google.com/macros/s/AKfycbwtO5GLfgWCawo0kuaLhuU3N7rzhmk_JurKy16xljFRG6KgVF-5qxiHt8CMojY9oinp/exec"


def tablo_oku(sayfa):

    url = (
        f"https://docs.google.com/spreadsheets/d/"
        f"{SHEET_ID}/gviz/tq?tqx=out:csv&sheet={sayfa}"
    )

    return pd.read_csv(url)


def personeller():
    return tablo_oku("Personeller")


def izinler():
    return tablo_oku("İzin Veritabanı")


def izin_gonder(veri):

    cevap = requests.post(
        SCRIPT_URL,
        json=veri,
        timeout=30
    )

    print("STATUS:", cevap.status_code)
    print("CEVAP:", cevap.text)

    return cevap.status_code == 200