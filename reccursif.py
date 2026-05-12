# ============================================
# UTS Praktikum Algoritma dan Pemrograman II
# Soal Rekursif
# ============================================

# ============================================
# CATATAN PENTING TENTANG REKURSIF:
# Rekursif adalah fungsi yang memanggil dirinya sendiri
# Harus memiliki BASE CASE (kondisi berhenti)
# Harus memiliki RECURSIVE CASE (memanggil diri dengan nilai yg lebih kecil)
# ============================================


# -------------------------------
# SOAL 1: Menghitung jumlah angka dari sebuah bilangan
# Contoh: 123 -> 1+2+3 = 6
# -------------------------------

def jumlah_angka_rekursif(n):
    """
    FUNGSI: Menghitung jumlah seluruh digit dari sebuah bilangan
    PARAMETER: n = bilangan yang akan dihitung digitnya (bisa positif/negatif)
    OUTPUT: jumlah dari semua digit (selalu positif)
    
    CONTOH:
    - jumlah_angka_rekursif(123) -> 1+2+3 = 6
    - jumlah_angka_rekursif(9876) -> 9+8+7+6 = 30
    - jumlah_angka_rekursif(-505) -> 5+0+5 = 10
    """
    
    # ----- LANGKAH 1: TANGANI BILANGAN NEGATIF -----
    # Jika bilangan negatif (contoh: -505), ubah dulu jadi positif (505)
    # Ini memudahkan perhitungan karena digitnya sama saja
    if n < 0:
        n = -n  # ubah nilai n menjadi positif
    
    # ----- LANGKAH 2: BASE CASE (KONDISI BERHENTI) -----
    # Jika bilangan hanya terdiri dari 1 digit (0 sampai 9)
    # Maka jumlah digitnya adalah bilangan itu sendiri
    # Contoh: n = 5 -> return 5
    if n < 10:
        return n
    
    # ----- LANGKAH 3: RECURSIVE CASE (PANGGIL DIRI SENDIRI) -----
    # Jika bilangan terdiri dari 2 digit atau lebih
    # Maka rumusnya: digit terakhir + jumlah digit dari sisa bilangan
    # Contoh n = 123:
    #   - n % 10 = 3 (digit terakhir)
    #   - n // 10 = 12 (sisa bilangan)
    #   - panggil fungsi lagi untuk menghitung digit dari 12
    else:
        return (n % 10) + jumlah_angka_rekursif(n // 10)


# -------------------------------
# SOAL 2: Menghitung perpangkatan bilangan (a^b)
# Contoh: 2^3 = 2 * 2 * 2 = 8
# -------------------------------

def pangkat_rekursif(a, b):
    """
    FUNGSI: Menghitung hasil perpangkatan a pangkat b (a^b)
    PARAMETER: 
        a = bilangan pokok (angka yang akan dipangkatkan)
        b = pangkat (bisa positif, nol, atau negatif)
    OUTPUT: hasil dari a^b
    
    CONTOH:
    - pangkat_rekursif(2, 3) -> 2^3 = 8
    - pangkat_rekursif(5, 0) -> 5^0 = 1
    - pangkat_rekursif(2, -2) -> 2^(-2) = 1/4 = 0.25
    """
    
    # ----- LANGKAH 1: BASE CASE UNTUK PANGKAT NOL -----
    # Rumus matematika: berapapun a, jika b = 0, maka a^0 = 1
    # Contoh: 2^0 = 1, 5^0 = 1, 100^0 = 1
    if b == 0:
        return 1
    
    # ----- LANGKAH 2: RECURSIVE CASE UNTUK PANGKAT POSITIF -----
    # Jika b > 0 (pangkat positif)
    # Gunakan rumus: a^b = a × a^(b-1)
    # Contoh: 2^3 = 2 × 2^2
    elif b > 0:
        return a * pangkat_rekursif(a, b - 1)
    
    # ----- LANGKAH 3: RECURSIVE CASE UNTUK PANGKAT NEGATIF -----
    # Jika b < 0 (pangkat negatif)
    # Gunakan rumus: a^(-b) = 1 / a^b
    # Contoh: 2^(-2) = 1 / 2^2 = 1/4 = 0.25
    else:
        return 1 / pangkat_rekursif(a, -b)


# -------------------------------
# BAGIAN UNTUK MENJALANKAN CONTOH (TIDAK AKAN JALAN SAAT DI-IMPORT)
# -------------------------------

# if __name__ == "__main__" adalah cara Python untuk mengecek apakah file ini
# dijalankan langsung (bukan di-import dari file lain)
# Kode di dalam blok ini hanya akan berjalan jika kita run file ini secara langsung
if __name__ == "__main__":
    
    print("=" * 50)
    print("DEMONSTRASI FUNGSI REKURSIF")
    print("=" * 50)
    
    # ========== DEMO SOAL 1: JUMLAH ANGKA ==========
    print("\n>>> SOAL 1: Menghitung Jumlah Digit Bilangan <<<\n")
    
    # Contoh 1: Bilangan positif biasa
    bilangan1 = 123
    hasil1 = jumlah_angka_rekursif(bilangan1)
    # f-string: cara Python untuk mencetak variabel di dalam string
    print(f"jumlah_angka_rekursif({bilangan1}) = {hasil1}")
    print("Penjelasan: 1 + 2 + 3 = 6\n")
    
    # Contoh 2: Bilangan dengan 4 digit
    bilangan2 = 9876
    hasil2 = jumlah_angka_rekursif(bilangan2)
    print(f"jumlah_angka_rekursif({bilangan2}) = {hasil2}")
    print("Penjelasan: 9 + 8 + 7 + 6 = 30\n")
    
    # Contoh 3: Bilangan negatif (fungsi akan mengubahnya jadi positif dulu)
    bilangan3 = -505
    hasil3 = jumlah_angka_rekursif(bilangan3)
    print(f"jumlah_angka_rekursif({bilangan3}) = {hasil3}")
    print("Penjelasan: Bilangan -505 diubah jadi 505, lalu 5+0+5 = 10\n")
    
    # ========== DEMO SOAL 2: PERPANGKATAN ==========
    print("\n>>> SOAL 2: Menghitung Perpangkatan Bilangan <<<\n")
    
    # Contoh 1: Pangkat positif (2^3 = 8)
    a, b = 2, 3
    hasil_pangkat = pangkat_rekursif(a, b)
    print(f"pangkat_rekursif({a}, {b}) = {hasil_pangkat}")
    print("Penjelasan: 2 × 2 × 2 = 8\n")
    
    # Contoh 2: Pangkat nol (5^0 = 1)
    a2, b2 = 5, 0
    hasil_pangkat2 = pangkat_rekursif(a2, b2)
    print(f"pangkat_rekursif({a2}, {b2}) = {hasil_pangkat2}")
    print("Penjelasan: Berapapun bilangan pangkat 0 hasilnya 1\n")
    
    # Contoh 3: Pangkat positif lainnya (3^4 = 81)
    a3, b3 = 3, 4
    hasil_pangkat3 = pangkat_rekursif(a3, b3)
    print(f"pangkat_rekursif({a3}, {b3}) = {hasil_pangkat3}")
    print("Penjelasan: 3 × 3 × 3 × 3 = 81\n")
    
    # Contoh 4: Bonus - Pangkat negatif (2^-2 = 0.25)
    print("\n--- BONUS: Perpangkatan dengan Pangkat Negatif ---\n")
    a4, b4 = 2, -2
    hasil_pangkat4 = pangkat_rekursif(a4, b4)
    print(f"pangkat_rekursif({a4}, {b4}) = {hasil_pangkat4}")
    print("Penjelasan: 2^(-2) = 1 / (2^2) = 1 / 4 = 0.25\n")
    
    print("=" * 50)
    print("DEMONSTRASI SELESAI")
    print("=" * 50)


# ============================================
# ILUSTRASI CARA KERJA REKURSIF (UNTUK PEMAHAMAN)
# ============================================

# ILUSTRASI jumlah_angka_rekursif(123):
#
# jumlah_angka_rekursif(123) -> 3 + jumlah_angka_rekursif(12)
#     jumlah_angka_rekursif(12) -> 2 + jumlah_angka_rekursif(1)
#         jumlah_angka_rekursif(1) -> 1 (BASE CASE tercapai!)
#     lalu hitung mundur: 2 + 1 = 3
# lalu hitung mundur: 3 + 3 = 6
#
# Jadi seperti menumpuk panggilan, lalu menyelesaikan dari yang paling kecil

# ILUSTRASI pangkat_rekursif(2, 3):
#
# pangkat_rekursif(2, 3) -> 2 × pangkat_rekursif(2, 2)
#     pangkat_rekursif(2, 2) -> 2 × pangkat_rekursif(2, 1)
#         pangkat_rekursif(2, 1) -> 2 × pangkat_rekursif(2, 0)
#             pangkat_rekursif(2, 0) -> 1 (BASE CASE tercapai!)
#         lalu hitung: 2 × 1 = 2
#     lalu hitung: 2 × 2 = 4
# lalu hitung: 2 × 4 = 8