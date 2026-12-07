import pandas as pd
import streamlit as st
from fungsi import (
    format_rupiah,
    hapus_produk_by_kode,
    tambah_produk_baru,
    ubah_stok,
)


def tampilkan():
    st.title("Produk & Stok Barang")

    tab1, tab2, tab3 = st.tabs(["Daftar Produk", "Tambah Produk", "Atur Stok"])

    with tab1:
        if not st.session_state.produk:
            st.info("Belum ada data produk.")
        else:
            df = pd.DataFrame(st.session_state.produk).copy()
            df["harga_tampil"] = df["harga"].apply(format_rupiah)
            df_tampil = df[["kode", "nama", "kategori", "harga_tampil", "stok"]].rename(
                columns={
                    "kode": "Kode",
                    "nama": "Nama Produk",
                    "kategori": "Kategori",
                    "harga_tampil": "Harga",
                    "stok": "Stok",
                }
            )
            st.dataframe(df_tampil, use_container_width=True, hide_index=True)

            st.subheader("Hapus Produk")
            pilihan = {f"{p['kode']} - {p['nama']}": p["kode"] for p in st.session_state.produk}
            pilih_label = st.selectbox("Pilih produk untuk dihapus", list(pilihan.keys()))
            if st.button("Hapus Produk"):
                if hapus_produk_by_kode(pilihan[pilih_label]):
                    st.success("Produk berhasil dihapus.")
                    st.rerun()

    with tab2:
        with st.form("form_produk_baru", clear_on_submit=True):
            kode = st.text_input("Kode Produk", placeholder="Contoh: PRD-004")
            nama = st.text_input("Nama Produk", placeholder="Contoh: Es Teh Manis")
            kategori = st.selectbox(
                "Kategori", ["Makanan", "Minuman", "Sembako", "Snack", "Lainnya"]
            )
            harga = st.number_input("Harga Satuan (Rp)", min_value=500, step=500, value=5000)
            stok = st.number_input("Stok Awal", min_value=0, step=1, value=10)

            simpan = st.form_submit_button("Simpan Produk")
            if simpan:
                sukses, pesan = tambah_produk_baru(kode, nama, kategori, int(harga), int(stok))
                if sukses:
                    st.success(pesan)
                    st.rerun()
                else:
                    st.error(pesan)

    with tab3:
        if not st.session_state.produk:
            st.info("Belum ada produk untuk diubah stoknya.")
        else:
            opsi = {
                f"{p['kode']} - {p['nama']} (Stok: {p['stok']})": p["kode"]
                for p in st.session_state.produk
            }
            label_stok = st.selectbox("Pilih Produk", list(opsi.keys()))
            aksi = st.radio("Aksi Stok", ["Tambah Stok", "Kurangi Stok"], horizontal=True)
            jumlah = st.number_input("Jumlah", min_value=1, step=1, value=1)

            if st.button("Update Stok"):
                selisih = int(jumlah) if aksi == "Tambah Stok" else -int(jumlah)
                sukses, pesan = ubah_stok(opsi[label_stok], selisih)
                if sukses:
                    st.success(pesan)
                    st.rerun()
                else:
                    st.error(pesan)