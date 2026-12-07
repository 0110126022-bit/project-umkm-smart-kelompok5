import pandas as pd
import streamlit as st
from fungsi import format_rupiah, ringkasan_laporan


def tampilkan():
    st.title("Beranda UMKM Smart")
    st.caption("Ringkasan stok, kasir, dan performa penjualan toko.")

    total_omzet, jumlah_transaksi, total_item_terjual, nilai_stok = ringkasan_laporan()

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Total Omzet", format_rupiah(total_omzet))
    col2.metric("Jumlah Transaksi", jumlah_transaksi)
    col3.metric("Item Terjual", total_item_terjual)
    col4.metric("Estimasi Nilai Stok", format_rupiah(nilai_stok))

    st.divider()
    st.subheader("Peringatan Stok Menipis (<= 5)")

    produk_menipis = [p for p in st.session_state.produk if p["stok"] <= 5]
    if not produk_menipis:
        st.success("Semua stok produk masih aman.")
    else:
        df_menipis = pd.DataFrame(produk_menipis)[["kode", "nama", "kategori", "stok"]]
        st.dataframe(df_menipis, use_container_width=True, hide_index=True)