# •Buatlah GUI dengan Tkinter yang berisi:
#    –1 label judul Aplikasi prediksi Prodi Pilihan
#    –10 input nilai mata pelajaran
#    –1 button bertuliskan Hasil Prediksi
#    –1 label luaran hasil prediksi
# •Atur posisi GUI sebaik mungkin!
# •Fungsi Hasil Prediksi menuliskan prodi TeknologiInformasi apapun input yang diberikan!

import tkinter as tk
from tkinter import ttk

def tampilkan_prediksi():
    """Mengubah teks pada label hasil untuk menampilkan prodi pilihan."""
    hasil_label.config(text="Hasil Prediksi Prodi: Teknologi Informasi")

# PENGATURAN WINDOW UTAMA
root = tk.Tk()
root.title("Aplikasi Prediksi Prodi Pilihan")
root.geometry("400x500")  
root.resizable(False, False)
root.config(bg="#f0f0f0")  

# STYLE UNTUK WIDGET
style = ttk.Style()
style.theme_use("clam")
style.configure("TLabel", background="#f0f0f0", font=("Arial", 10))
style.configure("TButton", font=("Arial", 10, "bold"))
style.configure("Title.TLabel", font=("Arial", 14, "bold"))

# MEMBUAT WIDGET 
# Label Judul
judul_label = ttk.Label(root, text="Aplikasi Prediksi Prodi Pilihan", style="Title.TLabel")
judul_label.grid(row=0, column=0, columnspan=2, pady=20, padx=10)

# Input Nilai Mata Pelajaran
# Daftar nama mata pelajaran (1-10)
daftar_mapel = [f"Mata Pelajaran {i}" for i in range(1, 11)]
list_entry_nilai = []

# Membuat 10 label dan 10 entry menggunakan loop
for i, nama_mapel in enumerate(daftar_mapel, start=1):
    mapel_label = ttk.Label(root, text=f"Nilai {nama_mapel}:")
    mapel_label.grid(row=i, column=0, sticky="w", padx=20, pady=5)

    nilai_entry = ttk.Entry(root, width=15)
    nilai_entry.grid(row=i, column=1, sticky="w", padx=20, pady=5)
    list_entry_nilai.append(nilai_entry)

# Tombol Hasil Prediksi
prediksi_button = ttk.Button(root, text="Hasil Prediksi", command=tampilkan_prediksi)
prediksi_button.grid(row=11, column=0, columnspan=2, pady=20)


hasil_label = ttk.Label(root, text="", font=("Arial", 12, "bold"), foreground="blue")
hasil_label.grid(row=12, column=0, columnspan=2, pady=10)


root.mainloop()