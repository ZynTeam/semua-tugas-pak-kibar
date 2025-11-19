#tebak angka

#import  random dan os dan time
# buat variabel isinya random darri 1 sampai 10
# looping di mulai 
# buat variabel input integer tebak
# jika variabel random dibawah tebakan maka
# output nya tebakan terlalu rendah
# jika variabel random di diatas tebakan maka
# output nya tebakan terlalu tinggi
# jika variabel random sama tebakan maka
# output nya tertebak!

import random
import os
import time

# buat angka random dari 1 sampai 10
angka_rahasia = random.randint(1, 10)

# looping dimulai
while True:
    try:
        tebak = int(input("Tebak angka (1-10): "))
    except ValueError:
        print("Masukkan angka yang valid!")
        continue

    if tebak < angka_rahasia:
        print("Tebakan terlalu rendah!")
    elif tebak > angka_rahasia:
        print("Tebakan terlalu tinggi!")
    else:
        print("Tertebak! Kamu benar!")
        break

    time.sleep(0.5)

