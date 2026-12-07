from datetime import datetime
import streamlit as st


def format_rupiah(angka: int) -> str:
    return f"Rp {int(angka):,}".replace(",", ".")


def cari_produk_by_kode(kode: str):
    for item in st.session_state.produk:
        if item["kode"].lower() == kode.strip().lower():
            return item
    return None


def tambah_produk_baru(kode: str, nama: str, kategori: str, harga: int, stok: int):
    kode_bersih = kode.strip().upper()
    nama_bersih = nama.strip()

    if not kode_bersih or not nama_bersih:
        return False, "Kode dan nama produk wajib diisi."

    if cari_produk_by_kode(kode_bersih) is not None:
        return False, f"Kode '{kode_bersih}' sudah dipakai produk lain."

    st.session_state.produk.append(
        {
            "kode": kode_bersih,
            "nama": nama_bersih,
            "kategori": kategori,
            "harga": int(harga),
            "stok": int(stok),
        }
    )
    return True, f"Produk '{nama_bersih}' berhasil ditambahkan."


def ubah_stok(kode: str, selisih: int):
    produk = cari_produk_by_kode(kode)
    if produk is None:
        return False, "Produk tidak ditemukan."

    stok_baru = produk["stok"] + int(selisih)
    if stok_baru < 0:
        return False, "Stok tidak boleh kurang dari 0."

    produk["stok"] = stok_baru
    return True, f"Stok '{produk['nama']}' sekarang menjadi {stok_baru}."


def hapus_produk_by_kode(kode: str):
    awal = len(st.session_state.produk)
    st.session_state.produk = [
        p for p in st.session_state.produk if p["kode"] != kode
    ]
    return len(st.session_state.produk) < awal


def tambah_ke_keranjang(kode: str, jumlah: int):
    produk = cari_produk_by_kode(kode)
    if produk is None:
        return False, "Produk tidak ditemukan."

    if jumlah <= 0:
        return False, "Jumlah beli minimal 1."

    if jumlah > produk["stok"]:
        return False, f"Stok '{produk['nama']}' hanya tersisa {produk['stok']}."

    for item in st.session_state.keranjang:
        if item["kode"] == produk["kode"]:
            total_qty = item["jumlah"] + int(jumlah)
            if total_qty > produk["stok"]:
                return False, f"Total di keranjang melebihi stok ({produk['stok']})."
            item["jumlah"] = total_qty
            item["subtotal"] = total_qty * item["harga"]
            return True, f"Jumlah '{produk['nama']}' di keranjang diperbarui."

    st.session_state.keranjang.append(
        {
            "kode": produk["kode"],
            "nama": produk["nama"],
            "harga": int(produk["harga"]),
            "jumlah": int(jumlah),
            "subtotal": int(produk["harga"]) * int(jumlah),
        }
    )
    return True, f"'{produk['nama']}' masuk ke keranjang."


def hitung_total_keranjang() -> int:
    return sum(item["subtotal"] for item in st.session_state.keranjang)


def proses_pembayaran(uang_diterima: int):
    if not st.session_state.keranjang:
        return False, "Keranjang masih kosong.", None

    total = hitung_total_keranjang()
    if uang_diterima < total:
        return False, "Uang yang diterima masih kurang.", None

    # Cek ulang stok sebelum potong
    for item in st.session_state.keranjang:
        produk = cari_produk_by_kode(item["kode"])
        if produk is None or produk["stok"] < item["jumlah"]:
            return False, f"Stok tidak mencukupi untuk '{item['nama']}'.", None

    # Kurangi stok produk
    for item in st.session_state.keranjang:
        produk = cari_produk_by_kode(item["kode"])
        produk["stok"] -= item["jumlah"]

    kembalian = int(uang_diterima) - total
    kode_trx = "TRX-" + datetime.now().strftime("%Y%m%d-%H%M%S")
    waktu = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    catatan = {
        "kode_transaksi": kode_trx,
        "waktu": waktu,
        "total_bayar": total,
        "uang_diterima": int(uang_diterima),
        "kembalian": kembalian,
        "items": [dict(x) for x in st.session_state.keranjang],
    }
    st.session_state.transaksi.insert(0, catatan)
    st.session_state.keranjang = []

    return True, "Transaksi berhasil disimpan!", catatan


def ringkasan_laporan():
    total_omzet = sum(t["total_bayar"] for t in st.session_state.transaksi)
    jumlah_transaksi = len(st.session_state.transaksi)
    total_item_terjual = sum(
        item["jumlah"]
        for t in st.session_state.transaksi
        for item in t["items"]
    )
    nilai_stok = sum(p["harga"] * p["stok"] for p in st.session_state.produk)
    return total_omzet, jumlah_transaksi, total_item_terjual, nilai_stok