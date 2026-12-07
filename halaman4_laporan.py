import pandas as pd
import streamlit as st
from fungsi import format_rupiah, ringkasan_laporan


def tampilkan():
    st.title("Laporan Penjualan")

    total_omzet, jumlah_transaksi, total_item_terjual, nilai_stok = ringkasan_laporan()

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Total Omzet", format_rupiah(total_omzet))
    c2.metric("Total Transaksi", jumlah_transaksi)
    c3.metric("Total Item Terjual", total_item_terjual)
    c4.metric("Nilai Sisa Stok", format_rupiah(nilai_stok))

    st.divider()
    if not st.session_state.transaksi:
        st.info("Belum ada transaksi yang selesai.")
        return

    rekap_rows = []
    for t in st.session_state.transaksi:
        rekap_rows.append(
            {
                "Kode Transaksi": t["kode_transaksi"],
                "Waktu": t["waktu"],
                "Total Bayar": t["total_bayar"],
                "Uang Diterima": t["uang_diterima"],
                "Kembalian": t["kembalian"],
            }
        )

    df_rekap = pd.DataFrame(rekap_rows)
    st.subheader("Riwayat Transaksi")
    st.dataframe(df_rekap, use_container_width=True, hide_index=True)

    csv = df_rekap.to_csv(index=False).encode("utf-8")
    st.download_button(
        "Download Laporan CSV",
        data=csv,
        file_name="laporan_umkm_smart.csv",
        mime="text/csv",
    )

    st.subheader("Detail Item Transaksi")
    kode_pilih = st.selectbox(
        "Pilih Kode Transaksi",
        [t["kode_transaksi"] for t in st.session_state.transaksi],
    )
    for t in st.session_state.transaksi:
        if t["kode_transaksi"] == kode_pilih:
            df_detail = pd.DataFrame(t["items"])[["kode", "nama", "harga", "jumlah", "subtotal"]]
            st.table(df_detail)
            break