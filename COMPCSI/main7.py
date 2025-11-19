# os, TIme
# os = ngaturin terminal 
# time = ngaturin waktu untuk tampil

import time,os

angka = 0 
while angka < 5:
    print("level",angka)
    time.sleep(2) #menambahkan delay
    os.system("cls") #menghilangkan tampilan keatas
    angka = angka + 1   