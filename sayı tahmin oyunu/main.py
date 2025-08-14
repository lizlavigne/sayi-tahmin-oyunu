import random


print("1 ile 100 arasında bir sayı tuttum tahmin edebilecek misin?")

sayi = random.randint(1, 100)
tahmin_sayisi = 0

while True:
    try:
        tahmin = int(input("Tahmininiz: "))
        tahmin_sayisi += 1

        if tahmin < sayi:
            print("Daha büyük bir sayı dene ")
        elif tahmin > sayi:
            print("Daha küçük bir sayı dene ")
        elif tahmin == sayi:
            print(f"tebrikler!!! {tahmin_sayisi} denemede buldun.")
            break
    except ValueError:
        print("Sadece sayı giriniz.")