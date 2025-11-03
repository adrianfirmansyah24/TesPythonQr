import qrcode

data = "ID002|Fathir Ahmad Abiansyah|fatir@gmail.com"
img = qrcode.make(data)
img.save("fathir_qr.png")

print("QR untuk Fathir berhasil dibuat ✅")
