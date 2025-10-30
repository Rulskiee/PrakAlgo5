### Programmer : M.Rizky Nurul Julhar
### Kamis, 30 Oktober
### Program untuk menghitung tiket masuk kebun binatang

def hitung_harga_tiket(umur):
    """Menghitung harga tiket berdasarkan umur"""
    if umur <= 2:
        return 0.00
    elif 3 <= umur <= 12:
        return 14.00
    elif umur >= 65:
        return 18.00
    else:
        return 23.00

def main():
    total_harga = 0.00
    
    print("Program Tiket Masuk Kebun Binatang")
    print("=" * 40)
    
    # Input umur secara berulang
    while True:
        try:
            input_umur = input("masukkan umur: ")
            if input_umur == "":
                break
                
            umur = int(input_umur)
            harga = hitung_harga_tiket(umur)
            
            if harga == 0.00:
                print("Gratis")
            else:
                print(f"Harga ${harga:.2f}")
            
            total_harga += harga
            print(f"Running total: {total_harga:.2f}")
            
        except ValueError:
            print("Masukkan umur yang valid!")
    
    # Input pembayaran
    if total_harga > 0:
        while True:
            try:
                uang_dibayar = float(input("masukkan jumlah uang: "))
                if uang_dibayar >= total_harga:
                    kembalian = uang_dibayar - total_harga
                    print(f"Running kembalian: {kembalian:.2f}")
                    break
                else:
                    print(f"Uang tidak cukup! Total: ${total_harga:.2f}")
            except ValueError:
                print("Masukkan jumlah uang yang valid!")
    else:
        print("Total harga: $0.00 - Tidak perlu pembayaran")

if __name__ == "__main__":
    main()