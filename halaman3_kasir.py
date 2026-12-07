import pandas as pd
import streamlit as st
from fungsi import (
    format_rupiah,
    hitung_total_keranjang,
    proses_pembayaran,
    tambah_ke_keranjang,
)


def tampilkan():
    st.title("Kasir")

    tersedia = [p for p in st.session_state.produk if p["stok"] > 0]
    if not tersedia:
        st.warning("Stok semua produk habis. Silakan tambah stok di halaman Produk & Stok Barang.")
        return

    kol_kiri, kol_kanan = st.columns([1, 1.3])

    with kol_kiri:
        st.subheader("Input Barang")
        opsi = {
            f"{p['nama']} - {format_rupiah(p['harga'])} (Stok: {p['stok']})": p["kode"]
            for p in tersedia
        }
        pilih_barang = st.selectbox("Pilih Produk", list(opsi.keys()))
        qty = st.number_input("Jumlah", min_value=1, step=1, value=1)

        if st.button("Masukkan ke Keranjang", use_container_width=True):
            sukses, pesan = tambah_ke_keranjang(opsi[pilih_barang], int(qty))
            if sukses:
                st.success(pesan)
                st.rerun()
            else:
                st.error(pesan)

    with kol_kanan:
        st.subheader("Keranjang Belanja")
        if not st.session_state.keranjang:
            st.info("Keranjang masih kosong.")
        else:
            df_k = pd.DataFrame(st.session_state.keranjang).copy()
            df_k["harga_tampil"] = df_k["harga"].apply(format_rupiah)
            df_k["subtotal_tampil"] = df_k["subtotal"].apply(format_rupiah)
            df_tampil = df_k[["kode", "nama", "harga_tampil", "jumlah", "subtotal_tampil"]].rename(
                columns={
                    "kode": "Kode",
                    "nama": "Produk",
                    "harga_tampil": "Harga",
                    "jumlah": "Qty",
                    "subtotal_tampil": "Subtotal",
                }
            )
            st.dataframe(df_tampil, use_container_width=True, hide_index=True)

            total = hitung_total_keranjang()
            st.metric("Total Belanja", format_rupiah(total))

            uang_bayar = st.number_input(
                "Uang Diterima (Rp)",
                min_value=0,
                step=1000,
                value=total,
            )

            selisih = int(uang_bayar) - total
            if selisih >= 0:
                st.write(f"Kembalian: **{format_rupiah(selisih)}**")
            else:
                st.write(f"Kurang: **{format_rupiah(abs(selisih))}**")

            b1, b2 = st.columns(2)
            with b1:
                if st.button("Bayar & Cetak Struk", type="primary", use_container_width=True):
                    sukses, pesan, catatan = proses_pembayaran(int(uang_bayar))
                    if sukses:
                        st.success(pesan)
                        st.info(
                            f"Kode: {catatan['kode_transaksi']} | "
                            f"Total: {format_rupiah(catatan['total_bayar'])} | "
                            f"Kembalian: {format_rupiah(catatan['kembalian'])}"
                        )
                        st.rerun()
                    else:
                        st.error(pesan)
            with b2:
                if st.button("Reset Keranjang", use_container_width=True):
                    st.session_state.keranjang = []
                    st.rerun()