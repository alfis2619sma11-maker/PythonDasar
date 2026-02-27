import turtle

# Setup layar dan kura-kura
t = turtle.Turtle()
t.speed(3)

def gambar_bendera(x, y, panjang):
    lebar = (panjang * 2) / 3  # Rasio standar bendera Indonesia adalah 2:3
    setengah_lebar = lebar / 2

    # Pindah ke posisi awal
    t.penup()
    t.goto(x, y)
    t.pendown()

    # 1. Menggambar Bagian Merah (Atas)
    t.color("black", "red") # Outline hitam, isi merah
    t.begin_fill()
    for _ in range(2):
        t.forward(panjang)
        t.left(90)
        t.forward(setengah_lebar)
        t.left(90)
    t.end_fill()

    # 2. Menggambar Bagian Putih (Bawah)
    t.penup()
    t.goto(x, y - setengah_lebar) # Pindah ke bawah bagian merah
    t.pendown()
    
    t.color("black", "white") # Outline hitam, isi putih
    t.begin_fill()
    for _ in range(2):
        t.forward(panjang)
        t.left(90)
        t.forward(setengah_lebar)
        t.left(90)
    t.end_fill()

    # 3. Menggambar Tiang Bendera
    t.penup()
    t.goto(x, y + setengah_lebar)
    t.pendown()
    t.color("brown")
    t.pensize(5)
    t.right(90)
    t.forward(lebar * 2.5) # Panjang tiang

# Jalankan fungsi
# Format: gambar_bendera(posisi_x, posisi_y, panjang_bendera)
gambar_bendera(-100, 50, 200)

# Selesai
t.hideturtle()
turtle.done()
