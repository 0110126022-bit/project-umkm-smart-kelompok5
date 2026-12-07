import streamlit as st

import halaman1_beranda
import halaman2_produk
import halaman3_kasir
import halaman4_laporan
from data import siapkan_data

# -------------- pengaturan halaman --------------
st.set_page_config(page_title="UMKM Smart", page_icon="🛒", layout="wide")

siapkan_data()

st.sidebar.title("UMKM Smart")
menu = st.sidebar.radio(
    "Pilih Halaman",
    ["Beranda", "Produk & Stok", "Kasir", "Laporan"],
)

if menu == "Beranda":
    halaman1_beranda.tampilkan()
elif menu == "Produk & Stok":
    halaman2_produk.tampilkan()
elif menu == "Kasir":
    halaman3_kasir.tampilkan()
elif menu == "Laporan":
    halaman4_laporan.tampilkan()