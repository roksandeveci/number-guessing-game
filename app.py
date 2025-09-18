import random
import time
print("""

Sayı Tahmin Oyunu
1 ile 1000 arasındaki sayıyı tahmin edin.

""")
rastgele_sayi=random.randint(1,1000)
tahmin_hakki=10
while True:
    tahmin=int(input("Tahmininiz:"))
    if(tahmin<rastgele_sayi):
        print("Bilgiler sorgulanıyor...")
        time.sleep(3)
        print("Daha yüksek sayı girin.")
        tahmin_hakki-=1
    elif(tahmin>rastgele_sayi):
        print("Bilgiler soruglanıyor...")
        time.sleep(3)
        print("Daha düşük sayı girin.")
        tahmin_hakki-=1
    else:
        print("Bilgiler sorgulanıyor...")
        time.sleep(3)
        print("Tahmininiz doğru sayı",rastgele_sayi)
        break
    if(tahmin_hakki==0):
        print("Tahmin hakkınız bitti.")
        break
