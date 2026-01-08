import os
from cli import tampilkan_menu, input_pilihan, pause
from utils import konversi_nilai_ke_label, konversi_label_ke_bobot

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

clear_screen()
tampilkan_menu()

while True:
    pilihan = input_pilihan()

    if pilihan == "1":
        nilai = float(input("Nilai Mahasiswa : "))
        label = konversi_nilai_ke_label(nilai)
        print("Label :", label)

        pause()
        clear_screen()
        tampilkan_menu()

    elif pilihan == "2":
        label = input("Label Nilai Mahasiswa : ")
        bobot = konversi_label_ke_bobot(label)
        print("Bobot :", bobot)

        pause()
        clear_screen()
        tampilkan_menu()

    elif pilihan == "3":
        jumlah_data = int(input("Jumlah Data : "))
        total_sks = 0

        for i in range(1, jumlah_data + 1):
            sks = int(input(f"sks {i}: "))
            total_sks += sks

        print("Total SKS :", total_sks)

        pause()
        clear_screen()
        tampilkan_menu()

    elif pilihan == "4":
        jumlah_data = int(input("Jumlah Data: "))

        list_sks = []
        list_nilai = []

        print("\n===== input sks =====")
        for i in range(1, jumlah_data + 1):
            sks = int(input(f"SKS {i}: "))
            list_sks.append(sks)

        print("\n===== input nilai Mahasiswa =====")
        for i in range(1, jumlah_data + 1):
            nilai = float(input(f"Nilai {i}: "))
            list_nilai.append(nilai)

        total_nilai = 0
        for i in range(jumlah_data):
            label = konversi_nilai_ke_label(list_nilai[i])
            bobot = konversi_label_ke_bobot(label)
            total_nilai += bobot * list_sks[i]

        print("\nTotal Nilai :", total_nilai)

        pause()
        clear_screen()
        tampilkan_menu()

    elif pilihan == "5":
        jumlah_data = int(input("Jumlah Data: "))

        list_sks = []
        list_nilai = []

        print("\n==== input sks ====")
        for i in range(1, jumlah_data + 1):
            sks = int(input(f"SKS {i}: "))
            list_sks.append(sks)

        print("\n==== input Nilai Mahasiswa ====")
        for i in range(1, jumlah_data + 1):
            nilai = float(input(f"Nilai {i}: "))
            list_nilai.append(nilai)

        total_sks = sum(list_sks)
        total_nilai = 0

        for i in range(jumlah_data):
            label = konversi_nilai_ke_label(list_nilai[i])
            bobot = konversi_label_ke_bobot(label)
            total_nilai += bobot * list_sks[i]

        if total_sks == 0:
            print("\nIPS : 0")
        else:
            ips = total_nilai / total_sks
            print("\nIPS :", round(ips, 2))

        pause()
        clear_screen()
        tampilkan_menu()

    elif pilihan == "6":
        print("\nProgram selesai")
        break

    else:
        print("\nPilihan tidak valid")
        pause()
        clear_screen()
        tampilkan_menu()
