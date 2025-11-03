import qrcode

data = "ID004|Rafasya Razka Noviandra|asyaaa@gmail.com"
img = qrcode.make(data)
img.save("asya_qr.png")

print("QR untuk asya berhasil dibuat!")