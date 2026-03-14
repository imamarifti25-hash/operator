# --- SISTEM ANALISIS PENJUALAN TOKO ONLINE ---

# 1. Input dari Pengguna (Input & Minimal 10 Variabel)
nama_pelanggan = input("Masukkan Nama Pelanggan: ")
jumlah_barang = int(input("Masukkan jumlah barang: "))
harga_barang = float(input("Masukkan harga per barang: "))
status_member = input("Apakah pelanggan member? (ya/tidak): ").lower() == "ya"
kode_input = input("Masukkan kode diskon (jika ada): ")

# Daftar variabel tambahan untuk perhitungan
biaya_pengiriman = 15000
daftar_kode_valid = ["HEMAT10", "PROMO20", "SALE30"]
data_cache = nama_pelanggan  # Untuk simulasi operator identitas

# --- TAHAP 1: Operator Aritmatika ---
total = jumlah_barang * harga_barang

# Potongan 5% jika beli > 10 barang
if jumlah_barang > 10:
    potongan_kuantitas = total * 0.05
    # --- TAHAP 2: Operator Penugasan ---
    total -= potongan_kuantitas 

# --- TAHAP 4: Operator Logika & Keanggotaan ---
# Diskon member: Member AND total > 500rb
if status_member and total > 500000:
    diskon_member = 50000
    total -= diskon_member
else:
    diskon_member = 0

# TAHAP 5: Operator Keanggotaan
if kode_input in daftar_kode_valid:
    promo = 25000
    total -= promo
    status_promo = "Berhasil digunakan"
else:
    status_promo = "Tidak valid"

# Tambah biaya pengiriman
total += biaya_pengiriman

# --- TAHAP 3: Operator Perbandingan ---
if total >= 1000000:
    kategori = "Pembelian Besar"
elif total >= 500000:
    kategori = "Pembelian Sedang"
else:
    kategori = "Pembelian Kecil"

# --- TAHAP 6: Operator Identitas ---
# Memeriksa apakah data yang dimasukkan sama dengan cache sistem
cek_identitas = nama_pelanggan is data_cache

# --- TAHAP 7: Operator Bitwise (Simulasi Keamanan) ---
status_transaksi = 6  # 110 dalam biner
izin_akses = 3        # 011 dalam biner
kode_keamanan = status_transaksi & izin_akses # Hasil: 2 (010)

# --- OUTPUT ANALISIS ---
print("\n" + "="*40)
print(f"HASIL ANALISIS TRANSAKSI: {nama_pelanggan.upper()}")
print("="*40)
print(f"Total Akhir Belanja  : Rp{total:,.2f}")
print(f"Kategori             : {kategori}")
print(f"Status Kode Diskon   : {status_promo}")
print(f"Data Match (ID)      : {cek_identitas}")
print(f"Bitwise Security Code: {kode_keamanan}")
print("="*40)