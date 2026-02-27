import tkinter as tk
from tkinter import messagebox

def hitung_biaya():
    try:
        jam_masuk = int(entry_masuk.get())
        jam_keluar = int(entry_keluar.get())
        
        if jam_keluar < jam_masuk:
            messagebox.showerror("Error", "Jam keluar tidak boleh lebih kecil dari jam masuk!")
            return
        
        lama = jam_keluar - jam_masuk
        tarif_per_jam = 2000
        total = lama * tarif_per_jam
        
        label_hasil.config(text=f"Lama Parkir: {lama} jam\nTotal Bayar: Rp {total}")
        
    except ValueError:
        messagebox.showerror("Error", "Masukkan angka yang benar!")

def reset():
    entry_masuk.delete(0, tk.END)
    entry_keluar.delete(0, tk.END)
    label_hasil.config(text="")

root = tk.Tk()
root.title("Program Parkir Sederhana")
root.geometry("320x300")

tk.Label(root, text="PROGRAM PARKIR", font=("Arial", 14)).pack(pady=10)

tk.Label(root, text="Jam Masuk (0-24)").pack()
entry_masuk = tk.Entry(root)
entry_masuk.pack()

tk.Label(root, text="Jam Keluar (0-24)").pack()
entry_keluar = tk.Entry(root)
entry_keluar.pack()

tk.Button(root, text="Hitung Biaya", command=hitung_biaya).pack(pady=5)
tk.Button(root, text="Reset", command=reset).pack()

label_hasil = tk.Label(root, text="", font=("Arial", 12))
label_hasil.pack(pady=10)

root.mainloop()