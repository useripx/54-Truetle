import turtle
import math

# Inisialisasi screen dan turtle
screen = turtle.Screen()
screen.title("Lingkaran dengan Efek Jangka")
screen.bgcolor("white")

# Membuat dua turtle untuk garis jangka
t1 = turtle.Turtle()
t2 = turtle.Turtle()

# Mengatur properti turtle
def setup_turtle(t, color):
    t.speed(3)  # Kecepatan menggambar
    t.pensize(2)  # Ketebalan garis
    t.color(color)
    t.hideturtle()

setup_turtle(t1, "red")
setup_turtle(t2, "blue")

# Fungsi untuk menggambar lingkaran dengan efek jangka
def draw_compass_circle(radius):
    # Posisi awal di tengah
    t1.penup()
    t2.penup()
    
    t1.goto(0, -radius)  # Garis pertama
    t2.goto(0, -radius)  # Garis kedua
    
    t1.pendown()
    t2.pendown()
    
    # Menggambar lingkaran
    for angle in range(0, 361, 5):  # Bergerak setiap 5 derajat
        # Konversi sudut ke radian
        rad = math.radians(angle)
        
        # Hitung posisi pada lingkaran
        x = radius * math.sin(rad)
        y = -radius * math.cos(rad)
        
        # Gerakkan kedua garis
        t1.goto(0, 0)  # Garis pertama selalu ke pusat
        t1.goto(x, y)  # Kemudian ke titik pada lingkaran
        
        t2.goto(x, y)  # Garis kedua langsung ke titik pada lingkaran

# Menggambar lingkaran dengan radius 100
draw_compass_circle(100)

# Tutup jendela saat diklik
screen.exitonclick()