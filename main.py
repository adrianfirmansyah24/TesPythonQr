import qrcode

data = "ID001|Adrian Firmanyah|adrianfirmansyah055@gmail.com"
img = qrcode.make(data)
img.save("data_qr.png")

print("qr berhasil dibuat")