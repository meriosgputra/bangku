# 1. Input (Meminta data dari pengguna)
nama = input("Masukkan nama Anda: ") # Pengguna mengetik nama, disimpan di variabel 'nama'
umur_str = input("Masukkan umur Anda: ") # Input umur (string)
NIM = input("Masukan Nim Anda: ")
Suku = input("Masukan Suku Anda: ")
No_HP = input("Masukan No Hp Anda: ") 
# 2. Proses (Mengolah data)
# Mengubah string umur menjadi integer untuk perhitungan
umur = int(umur_str)
tahun_lahir = 2025 - umur # Contoh proses: menghitung tahun lahir
pesan = f"Halo, {nama}! dengan nim {NIM} Bersuku {Suku} dan no Hp {No_HP} Anda lahir sekitar tahun {tahun_lahir}." # Menggabungkan teks dan variabel

# 3. Output (Menampilkan hasil ke pengguna)
print(pesan) # Menampilkan pesan yang sudah diproses
