import pandas as pd

# 1. Baca dataset
df = pd.read_excel("dataset_penjualan_coffeeshop.xlsx")

print("=== JUMLAH DATA AWAL ===")
print(df.shape)

# A. Menghapus duplikasi
print("\n=== MENGHAPUS DUPLIKASI ===")
df = df.drop_duplicates()

# B. Menangani missing value
print("\n=== MISSING VALUE SEBELUM PERBAIKAN ===")
print(df.isnull().sum())

df = df.fillna({
    "Tanggal": "2025-01-01",
    "Kategori": "Tidak diketahui",
    "Nama_Item": "Tidak diketahui",
    "Jumlah": 0,
    "Total_Penjualan": 0
})

# C. Menghapus baris kosong DAN baris bernilai 0
print("\n=== MENGHAPUS BARIS KOSONG & YANG BERNILAI 0 ===")

# Hapus baris yang cell-nya "" (string kosong)
df = df.replace("", pd.NA)
df = df.dropna()

# Hapus baris yang kolom Jumlah atau Total nilai = 0
df = df[(df["Jumlah"] != 0) & (df["Total_Penjualan"] != 0)]

print("Jumlah data setelah pembersihan:", df.shape)

# Simpan hasil
df.to_excel("dataset_clean.xlsx", index=False)

print("\n=== DATA CLEANING SELESAI ===")
