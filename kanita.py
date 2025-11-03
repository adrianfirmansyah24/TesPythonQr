import cv2
from pyzbar.pyzbar import decode

# Buka kamera
cam = cv2.VideoCapture(0)

if not cam.isOpened():
    print("Kamera tidak bisa diakses!")
else:
    print("Kamera berhasil dibuka! Arahkan QR code ke kamera. Tekan 'q' untuk keluar.")
    
    while True:
        ret, frame = cam.read()
        if not ret:
            print("Gagal membaca frame!")
            break

        # Deteksi dan decode QR di frame
        codes = decode(frame)
        for code in codes:
            data = code.data.decode('utf-8')
            print(f"QR Terdeteksi: {data}")

            # Buat kotak di sekitar QR
            (x, y, w, h) = code.rect
            cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
            cv2.putText(frame, data, (x, y - 10),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)

        cv2.imshow("QR Scanner", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cam.release()
    cv2.destroyAllWindows()
