nama = input("Masukan namamu: ")
nisn = input("Maukan NISN: ")
kelas = input("Masukan kelasmu: ")

t = float(input("Masukan nilai tugas: "))
h = float(input("Masukan nilai tugas harian: "))
u = float(input("Masukan nilai uts: "))
uas = float(input("Masukan nilai uas: "))
nilaitotal = (0.2 * t) + (0.2 * h) + (0.2 * u) + (0.4 * uas)
predikat = None
#Hasil
if nilaitotal >= 85 :
    predikat = "A"
elif nilaitotal >= 75 :
    predikat = "B"
elif nilaitotal >= 65:
    predikat = "C"
else:
    predikat = "Tak lulus"

print("Nilai totalmu: ", nilaitotal, "Predikat anda: ", predikat)
