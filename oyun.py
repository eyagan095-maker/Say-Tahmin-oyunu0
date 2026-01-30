import random
import winsound

while True:

    can = 5
    skor = 0

    while True:
        sayi = random.randint(1, 10)
        tahmin = int(input("1-10 arasındaki sayıyı tahmin et: "))

        if tahmin == sayi:
            print("🎯 Doğru!")
            skor += 1
            winsound.Beep(750, 300)
        else:
            print("❌ Yanlış! Doğru sayı:", sayi)
            can -= 1
            winsound.Beep(300, 300)

        print("Skor:", skor, "| Kalan can:", can)

        if skor == 10:
            print("🏆 KAZANDIN!")
            winsound.Beep(750,600)
            winsound.Beep(450,600)
            break

        if can == 0:
            print("💀 Game Over")
            winsound.Beep(150,500)
            break

    secim = input("Tekrar oynamak ister misin? (e/h): ").lower()
    if secim != "e":
        print("👋 Çıkış yapıldı")
        break
