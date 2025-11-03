import qrcode

data = "ID003|Dini Sofiana|dinisofiana@gmail.com"
img = qrcode.make(data)
img.save("dini_qr.png")

print("QR untuk dini berhasil dibuat!")