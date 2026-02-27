import turtle

# Setup layar dan kura-kura
t = turtle.Turtle()
t.speed(3)
t.pensize(2)

def pindah(x, y):
    """Fungsi pembantu untuk memindahkan kura-kura tanpa menggambar"""
    t.penup()
    t.goto(x, y)
    t.pendown()

def persegi_panjang(panjang, lebar, warna):
    t.color(warna)
    for _ in range(2):
        t.forward(panjang)
        t.left(90)
        t.forward(lebar)
        t.left(90)

def segitiga_sama_sisi(sisi, warna):
    t.color(warna)
    for _ in range(3):
        t.forward(sisi)
        t.left(120)

def trapesium(sisi_bawah, sisi_miring, tinggi, warna):
    # Catatan: Ini adalah trapesium sama kaki sederhana
    t.color(warna)
    t.forward(sisi_bawah)
    t.left(120)
    t.forward(sisi_miring)
    t.left(60)
    t.forward(sisi_bawah - (sisi_miring)) # Panjang atas disesuaikan
    t.left(60)
    t.forward(sisi_miring)
    t.left(120)

def jajar_genjang(alas, miring, warna):
    t.color(warna)
    for _ in range(2):
        t.forward(alas)
        t.left(60)
        t.forward(miring)
        t.left(120)

def belah_ketupat(sisi, warna):
    t.color(warna)
    t.left(45) # Memutar arah agar terlihat seperti berlian
    for _ in range(2):
        t.forward(sisi)
        t.left(90)
        t.forward(sisi)
        t.left(90)

# --- Proses Menggambar ---

# 1. Persegi Panjang
pindah(-250, 100)
persegi_panjang(100, 50, "blue")

# 2. Segitiga
pindah(-50, 100)
segitiga_sama_sisi(80, "red")

# 3. Trapesium
pindah(100, 100)
trapesium(120, 60, 50, "green")

# 4. Jajar Genjang
pindah(-250, -100)
jajar_genjang(100, 60, "purple")

# 5. Belah Ketupat
pindah(50, -150)
belah_ketupat(70, "orange")

# Selesai
t.hideturtle()
turtle.done()
