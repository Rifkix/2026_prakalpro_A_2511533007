listMahasiswa = input("List Absen: ").split()
pengumpulan = input("Pengumpulan: ").split()

dikumpul = set(pengumpulan)
tdkDikumpul = set(listMahasiswa) - dikumpul

print("Submitted: ", len(dikumpul), "students")
print("Not submitted: ", len(tdkDikumpul), "students")

for number in listMahasiswa:
    if number not in dikumpul:
        print(number) 