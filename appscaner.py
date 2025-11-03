from flask import Flask, render_template, request
import mysql.connector
import qrcode
import os

app = Flask(__name__)

# Pastikan folder untuk QR sudah ada
os.makedirs("static/qr_codes", exist_ok=True)

# Koneksi ke database MySQL
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="PasswordBaru123!",   # update di sini
    database="absensi_db",
    port =3320
)

@app.route('/')
def form():
    return render_template('form.html')

@app.route('/submit', methods=['POST'])
def submit():
    id = request.form['id']
    nama = request.form['nama']
    email = request.form['email']

    cursor = db.cursor()
    sql = "INSERT INTO peserta (id, nama, email) VALUES (%s, %s, %s)"
    cursor.execute(sql, (id, nama, email))
    db.commit()

    # Generate QR code
    data = f"{id}|{nama}|{email}"
    filename = f"{id}.png"
    qr_path = f"static/qr_codes/{filename}"

    img = qrcode.make(data)
    img.save(qr_path)

    return render_template('result.html', nama=nama, qr_path=qr_path)

if __name__ == '__main__':
    app.run(debug=True)
