### Programmer : M.Rizky Nurul Julhar
### Kamis, 30 Oktober
### Program untuk merata-ratakan nilai

def hitung_rata_rata_nilai():
    """
    Fungsi untuk merata-ratakan nilai sesuai dengan kategori huruf
    """
    # Mapping nilai huruf ke angka
    nilai_mapping = {
        'A': 4.00,
        'A-': 3.75,
        'B+': 3.50,
        'B': 3.00,
        'B-': 2.75,
        'C+': 2.50,
        'C': 2.00,
        'C-': 1.75,
        'D': 1.50,
        'E': 1.25
    }
    
    print("Program Konversi Nilai Huruf ke Angka dan Menghitung Rata-rata")
    print("=" * 60)
    print("Kategori yang tersedia: A, A-, B+, B, B-, C+, C, C-, D, E")
    print("=" * 60)
    
    # Input jumlah nilai
    while True:
        try:
            jumlah_nilai = int(input("Masukkan jumlah nilai yang akan diinput: "))
            if jumlah_nilai > 0:
                break
            else:
                print("Jumlah nilai harus lebih dari 0!")
        except ValueError:
            print("Masukkan angka yang valid!")
    
    total_nilai = 0
    nilai_list = []
    
    # Input nilai
    for i in range(jumlah_nilai):
        while True:
            nilai_huruf = input(f"Masukkan nilai ke-{i+1} (A/A-/B+/B/B-/C+/C/C-/D/E): ").strip().upper()
            
            if nilai_huruf in nilai_mapping:
                nilai_angka = nilai_mapping[nilai_huruf]
                total_nilai += nilai_angka
                nilai_list.append((nilai_huruf, nilai_angka))
                print(f"→ {nilai_huruf} = {nilai_angka:.2f}")
                break
            else:
                print("Kategori nilai tidak valid! Silakan masukkan kategori yang benar.")
    
    # Hitung rata-rata
    rata_rata = total_nilai / jumlah_nilai
    
    # Tampilkan hasil
    print("\n" + "=" * 60)
    print("HASIL PERHITUNGAN")
    print("=" * 60)
    
    for i, (huruf, angka) in enumerate(nilai_list, 1):
        print(f"Nilai {i}: {huruf} = {angka:.2f}")
    
    print(f"\nTotal Nilai: {total_nilai:.2f}")
    print(f"Jumlah Nilai: {jumlah_nilai}")
    print(f"Rata-rata Nilai: {rata_rata:.2f}")
    
    # Konversi kembali rata-rata ke kategori huruf (aproksimasi)
    kategori_rata_rata = konversi_ke_huruf(rata_rata)
    print(f"Kategori Rata-rata: {kategori_rata_rata}")
    
    return rata_rata

def konversi_ke_huruf(nilai_angka):
    """
    Fungsi untuk mengkonversi nilai angka kembali ke kategori huruf
    """
    if nilai_angka >= 3.875:
        return "A"
    elif nilai_angka >= 3.625:
        return "A-"
    elif nilai_angka >= 3.25:
        return "B+"
    elif nilai_angka >= 2.875:
        return "B"
    elif nilai_angka >= 2.625:
        return "B-"
    elif nilai_angka >= 2.25:
        return "C+"
    elif nilai_angka >= 1.875:
        return "C"
    elif nilai_angka >= 1.625:
        return "C-"
    elif nilai_angka >= 1.375:
        return "D"
    else:
        return "E"

# Jalankan program
if __name__ == "__main__":
    hitung_rata_rata_nilai()