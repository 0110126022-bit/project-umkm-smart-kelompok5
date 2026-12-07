import streamlit as st


def siapkan_data():
    if "produk" not in st.session_state:
        st.session_state.produk = [
            {
                "kode": "PRD-001",
                "nama": "Kopi Susu Gula Aren",
                "kategori": "Minuman",
                "harga": 15000,
                "stok": 20,
            },
            {
                "kode": "PRD-002",
                "nama": "Roti Bakar Coklat",
                "kategori": "Makanan",
                "harga": 12000,
                "stok": 15,
            },
            {
                "kode": "PRD-003",
                "nama": "Air Mineral Botol",
                "kategori": "Minuman",
                "harga": 4000,
                "stok": 4,
            },
        ]

    if "keranjang" not in st.session_state:
        st.session_state.keranjang = []

    if "transaksi" not in st.session_state:
        st.session_state.transaksi = []