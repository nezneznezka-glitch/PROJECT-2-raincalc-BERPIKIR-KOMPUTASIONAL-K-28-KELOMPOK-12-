def input_awal():
    print("=== INPUT DATA DRAINASE ===")

    nama = input("Lokasi Saluran: ")
    intensitas = float(input("Intensitas hujan (mm/jam): "))
    luas = float(input("Luas araea (hektar): "))

    print("Jenis area:")
    print("1. Beton/aspal")
    print("2. Bangunan")
    print("3. Tanah")
    print("4. Taman/rumput")

    pilihan = int(input("Pilih jenis permukaan (1-4): "))

    while pilihan <1 or pilihan >4:
        print ("Pilihan tidak valid!")
        pilihan = int(input("Pilih ulang (1-4): "))

    if pilihan==1:
        c = 0.90
        permukaan = "Beton/aspal"
    elif pilihan==2:
        c = 0.80
        permukaan = "Bangunan"
    elif pilihan==3:
        c = 0.30
        permukaan = "Tanah"
    else:
        c = 0.20
        permukaan = "Tanaman/rumput"


    print("=== DIMENSI SALURAN ===")

    lebar = float(input("Lebar saluran (m): "))
    kedalaman = float(input("Kedalaman saluran (m): "))
    slope_persen = float(input("Kemiringan saluran (%): "))


    slope = slope_persen / 100

    print("Material saluran:")
    print("1. Beton halus (n = 0.013)")
    print("2. Beton kasar (n = 0.015)")
    print("3. Tanah (n = 0.025)")
    print("4. Vegetasi (n = 0.035)")
    print("5. Input nilai Manning sendiri")

    material = int(input("Pilih material (1-5): "))

    while material <1 or material >5:
        print("Pilihan tidak valid!")
        material = int(input("Pilih ulang material (1-5): "))

    if material == 1:
        manning_n = 0.013
    elif material == 2:
        manning_n = 0.015
    elif material == 3:
        manning_n = 0.025
    elif material == 4:
        manning_n = 0.035
    else:
        manning_n = float(input("Masukkan nilai Manning n: "))

    data = [ nama, intensitas, luas, pilihan, permukaan,c, lebar, kedalaman, slope, manning_n ]

    print("Data saluran berhasil dimasukkan!")

    return data

def hitung_debit(data):
    c = data[5]
    i = data[1]
    a = data[2]

    Q = 0.00278 * c * i * a

    return Q

def hitung_kapasitas(data):
    lebar = data[6]
    kedalaman = data[7]
    slope = data[8]
    manning_n = data[9]

    # Luas penampang basah
    A = lebar * kedalaman

    # Keliling basah
    P = lebar + (2 * kedalaman)

    # Jari-jari hidrolisis
    R = A / P

    # Kecepatan aliran (Manning)
    V = (1 / manning_n) * (R ** (2 / 3)) * (slope ** 0.5)

    # Kapasitas saluran
    Q = A * V

    return A, P, R, V, Q

def tampilkan_kapasitas(data):
    A, P, R, V, Q = hitung_kapasitas(data)

    print("=== HASIL KAPASITAS SALURAN ===")
    print("Luas penampang basah:", round(A, 4), "m^2")
    print("Keliling basah:", round(P, 4), "m")
    print("Jari-jari hidrolisis:", round(R, 4), "m")
    print("Kecepatan aliran:", round(V, 4), "m/s")
    print("Kapasitas saluran:", round(Q, 4), "m^3/s")

    return Q

def cek_status(Q_limpasan, Q_kapasitas):
    persen = (Q_limpasan / Q_kapasitas) * 100

    q_lim = round(Q_limpasan, 4)
    q_kap = round(Q_kapasitas, 4)

    if q_lim > q_kap:
        status = "BANJIR"
        pesan = "Debit limpasan melebihi kapasitas drainase."
    elif q_lim == q_kap:
        status = "BANJIR"
        pesan = "Saluran penuh dan tidak memiliki kapasitas tambahan."
    else:
        status = "AMAN"
        pesan = "Saluran masih mampu menampung debit limpasan."

    return status, pesan, persen

# PROGRAM UTAMA
data = input_awal()

Q_limpasan = hitung_debit(data)
Q_kapasitas = tampilkan_kapasitas(data)

print("=== PERBANDINGAN DEBIT ===")
print("Debit limpasan:", round(Q_limpasan, 4), "m^3/s")
print("Debit kapasitas:", round(Q_kapasitas, 4), "m^3/s")

status, pesan, persen = cek_status(Q_limpasan, Q_kapasitas)

print("=== STATUS SALURAN ===")
print("Saluran terisi:", round(persen, 2), "%")
print("Status:", status)
print("Keterangan:", pesan)


