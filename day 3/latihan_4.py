import turtle

# Setup layar dan kura-kura
screen = turtle.Screen()
screen.bgcolor("#f0f0f0") # Warna latar belakang abu muda

t = turtle.Turtle()
t.speed(0) # Kecepatan maksimal
t.left(90) # Menghadap ke atas
t.penup()
t.goto(0, -200) # Mulai dari bawah tengah
t.pendown()
t.color("#4b2e1e") # Warna cokelat batang

def gambar_pohon(panjang_cabang, tebal):
    if panjang_cabang > 5:
        # Atur ketebalan garis
        t.pensize(tebal)
        
        # Gambar cabang utama
        t.forward(panjang_cabang)
        
        # Membuat cabang kanan
        t.right(25)
        gambar_pohon(panjang_cabang - 12, tebal * 0.7)
        
        # Kembali ke posisi awal dan membuat cabang kiri
        t.left(50)
        gambar_pohon(panjang_cabang - 12, tebal * 0.7)
        
        # Kembali ke arah asal dan mundur ke pangkal
        t.right(25)
        
        # Memberikan warna hijau jika sudah di ujung (daun)
        if panjang_cabang < 20:
            t.color("green")
        else:
            t.color("#4b2e1e")
            
        t.penup()
        t.backward(panjang_cabang)
        t.pendown()

# Memanggil fungsi: gambar_pohon(panjang awal, ketebalan awal)
gambar_pohon(80, 10)

t.hideturtle()
screen.exitonclick()
