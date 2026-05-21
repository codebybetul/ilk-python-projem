import tkinter as tk

# =========================
# PENCERE
# =========================
pencere = tk.Tk()
pencere.title("Kişisel Sayfam")
pencere.geometry("850x600")
pencere.configure(bg="#f2f2f2")

# =========================
# BAŞLIK
# =========================
baslik = tk.Label(
    pencere,
    text="Merhaba, ben Fatma Betül Karadeniz",
    font=("Arial", 22, "bold"),
    bg="#f2f2f2",
    fg="#2c3e50"
)
baslik.pack(pady=15)

alt_baslik = tk.Label(
    pencere,
    text="Eğitim Hayatım",
    font=("Arial", 14),
    bg="#f2f2f2",
    fg="#7f8c8d"
)
alt_baslik.pack(pady=5)

# =========================
# METİN ALANI (SCROLLLU)
# =========================
cerceve = tk.Frame(pencere, bg="#f2f2f2")
cerceve.pack(fill="both", expand=True, padx=20, pady=20)

scrollbar = tk.Scrollbar(cerceve)
scrollbar.pack(side="right", fill="y")

text = tk.Text(
    cerceve,
    wrap="word",
    font=("Arial", 12),
    yscrollcommand=scrollbar.set,
    bg="white",
    fg="#2c3e50",
    padx=15,
    pady=15,
    relief="flat"
)
text.pack(fill="both", expand=True)

scrollbar.config(command=text.yview)

# =========================
# GÜNCEL EĞİTİM METNİ
# =========================
metin = """
EĞİTİM HAYATIM

Eğitim hayatıma Çankırı Eldivan Yüzüncü Yıl İlkokulu’nda anaokulu eğitimi alarak başladım.

İlkokul eğitimime Çankırı Adnan Menderes İlkokulu’nda devam ettim ve 1, 2, 3 ve 4. sınıfları burada tamamladım.

Daha sonra 5. sınıf eğitimimi Çankırı İsmet İnönü İlkokulu’nda tamamladım.

Ortaokul eğitimim için Ankara’ya taşındım ve Pursaklar Ayyıldız Ortaokulu’nda 6, 7 ve 8. sınıfları bitirdim.

Lise eğitimimi Pursaklar İmam Hatip Anadolu Lisesi’nde okuyarak tamamladım ve 2019 yılında mezun oldum.

Üniversite eğitimime Çankırı Karatekin Üniversitesi’nde Uluslararası İlişkiler bölümünde başladım ve 2024 yılında lisans mezunu oldum.

Şu anda ise Ostim Teknik Üniversitesi’nde Bilgisayar Programcılığı 1. sınıf öğrencisi olarak eğitim hayatıma devam etmekteyim.
"""

text.insert("1.0", metin)
text.config(state="disabled")

# =========================
# ALT YAZI
# =========================
footer = tk.Label(
    pencere,
    text="© 2026 - Kişisel Eğitim Sayfası",
    font=("Arial", 10),
    bg="#f2f2f2",
    fg="#95a5a6"
)
footer.pack(pady=10)

# =========================
# ÇALIŞTIR
# =========================
pencere.mainloop()