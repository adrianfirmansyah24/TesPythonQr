import random

angkaRandom = random.randint(0,9)

change = 3

while change > 0:
    tebakan = int(input("masukkan tebakanmu: "))
    
    if change == angkaRandom:
        print("kacau lek, tebakan lu bener")
        break
    elif change < angkaRandom:
        print("kekurangan itu tolol, tambahin lagi anjeng")
        break
    else:
        print("ketinggian tolol, kurangin dikit lah bangsat")

    change -= 1
    print(f"yah tolol dah, goblok si jadi orang ga bisa nebak, kesempatan lu tinggal {change} ")
    
if change == 0:
    print(f"goblok tolol bego, gitu aja ga bisa jawab, jawabannya {angkaRandom}")