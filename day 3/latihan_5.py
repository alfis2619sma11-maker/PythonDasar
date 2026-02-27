import turtle
import random

# Setup layar dan kura-kura
t = turtle.Turtle()
t.speed(0) # Kecepatan paling tinggi
screen = turtle.Screen()
screen.bgcolor("black") # Latar belakang hitam agar bintang terlihat bersinar

def gambar_bintang(x, y, ukuran, warna):
    """Fungsi untuk menggambar satu bintang di koordinat tertentu"""
    t.penup()
    t.goto(x, y)
    t.setheading(0) # Memastikan bintang menghadap arah yang benar
    t.pendown()
    
    t.color(warna)
    t.begin_fill()
    for _ in range(5):
        t.forward(ukuran)
        t.right(144) # Sudut ajaib untuk bintang 5 sudut
    t.end_fill()

# 1. Menggambar satu bintang besar di tengah
gambar_bintang(-50, 20, 100, "yellow")

# 2. Membuat pola taburan bintang kecil secara acak
warna_bintang = ["white", "gold", "yellow", "lightyellow", "skyblue"]

for _ in range(20):
    x_acak = random.randint(-300, 300)
    y_acak = random.randint(-200, 250)
    ukuran_acak = random.randint(10, 30)
    warna_acak = random.choice(warna_bintang)
    
    gambar_bintang(x_acak, y_acak, ukuran_acak, warna_acak)

# Selesai
t.hideturtle()
screen.exitonclick()
