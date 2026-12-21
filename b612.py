import json
import math
import os
import random
import tkinter as tk
from tkinter import messagebox

GENISLIK, YUKSEKLIK = 920, 560
YILDIZ_SAYISI = 160
DOSYA_ADI = "rose_notes.json"

ilk_not = (
    "Ben onu anlıyordum. Yanlış yaptığında bile anlıyordum. "
    "Onu sevdiğim için anlayacak bir sebep buluyordum. O da öyle yapar sanmıştım."
)


def notlari_oku():
    if not os.path.exists(DOSYA_ADI):
        return [ilk_not]
    try:
        with open(DOSYA_ADI, "r", encoding="utf-8") as dosya:
            veri = json.load(dosya)
        return veri if veri else [ilk_not]
    except Exception:
        return [ilk_not]


def notlari_kaydet(notlar):
    with open(DOSYA_ADI, "w", encoding="utf-8") as dosya:
        json.dump(notlar, dosya, ensure_ascii=False, indent=2)


notlar = notlari_oku()
aktif_not = notlar[-1]

pencere = tk.Tk()
pencere.title("B-612")
tuval = tk.Canvas(pencere, width=GENISLIK, height=YUKSEKLIK, bg="#050816", highlightthickness=0)
tuval.pack()

gul_acik = False
yilan_ici = False
not_penceresi = None

gul_alan = (0, 0, 0, 0)
yilan_alan = (0, 0, 0, 0)

# (x, y, boyut, faz, hiz)
yildizlar = [
    (
        random.uniform(0, GENISLIK),
        random.uniform(0, YUKSEKLIK * 0.75),
        random.uniform(0.8, 2.2),
        random.uniform(0, math.tau),
        random.uniform(0.03, 0.08),
    )
    for _ in range(YILDIZ_SAYISI)
]

kayanlar = []


def yildiz_kaydir():
    x = random.uniform(GENISLIK * 0.2, GENISLIK * 0.95)
    y = random.uniform(0, YUKSEKLIK * 0.3)
    aci = random.uniform(math.radians(205), math.radians(245))
    hiz = random.uniform(11, 17)
    kayanlar.append({
        "x": x,
        "y": y,
        "vx": math.cos(aci) * hiz,
        "vy": -math.sin(aci) * hiz,
        "iz": [],
        "omur": random.randint(25, 42),
    })


def not_penceresi_ac():
    global not_penceresi
    if not_penceresi is not None and not_penceresi.winfo_exists():
        not_penceresi.lift()
        return

    win = tk.Toplevel(pencere)
    not_penceresi = win
    win.title("Gülün notu")
    win.geometry("460x300")
    win.configure(bg="#111827")

    tk.Label(win, text="Fanusa not bırak:", bg="#111827", fg="#f8fafc").pack(anchor="w", padx=14, pady=(12, 4))

    kutu = tk.Text(win, height=5, wrap="word", bg="#0b1020", fg="#f1f5f9", insertbackground="#fff")
    kutu.pack(fill="x", padx=14)
    kutu.insert("1.0", notlar[-1])

    tk.Label(win, text="Eskiler (çift tıkla):", bg="#111827", fg="#94a3b8").pack(anchor="w", padx=14, pady=(10, 4))

    liste = tk.Listbox(win, height=5, bg="#0b1020", fg="#cbd5e1", selectbackground="#be185d")
    liste.pack(fill="both", expand=True, padx=14)

    def listeyi_yenile():
        liste.delete(0, tk.END)
        for satir in reversed(notlar):
            liste.insert(tk.END, satir)

    listeyi_yenile()

    def eski_sec(_e=None):
        global aktif_not
        secili = liste.curselection()
        if secili:
            aktif_not = liste.get(secili[0])

    liste.bind("<Double-Button-1>", eski_sec)

    def kaydet():
        global aktif_not
        yazi = kutu.get("1.0", "end").strip()
        if not yazi:
            messagebox.showwarning("Boş", "Bir şeyler yaz önce.", parent=win)
            return
        notlar.append(yazi)
        notlari_kaydet(notlar)
        aktif_not = yazi
        listeyi_yenile()

    alt = tk.Frame(win, bg="#111827")
    alt.pack(fill="x", padx=14, pady=10)
    tk.Button(alt, text="Kaydet", command=kaydet, bg="#e11d48", fg="#fff", relief="flat", padx=14).pack(side="right")
    tk.Button(alt, text="Kapat", command=win.destroy, bg="#334155", fg="#f8fafc", relief="flat", padx=12).pack(side="right", padx=(0, 8))


def tiklandi(olay):
    global gul_acik, yilan_ici, aktif_not
    x, y = olay.x, olay.y

    x1, y1, x2, y2 = gul_alan
    if x1 <= x <= x2 and y1 <= y <= y2:
        gul_acik = True
        aktif_not = notlar[-1]
        not_penceresi_ac()
        return

    x1, y1, x2, y2 = yilan_alan
    if x1 <= x <= x2 and y1 <= y <= y2:
        yilan_ici = not yilan_ici
        aktif_not = (
            "Şapka değil, fili yutmuş boa yılanı."
            if yilan_ici
            else notlar[-1]
        )


tuval.bind("<Button-1>", tiklandi)


def sahneyi_ciz(t):
    global gul_alan, yilan_alan

    # B-612 gövdesi
    px, py, pr = GENISLIK // 2, YUKSEKLIK + 140, 340
    tuval.create_oval(px - pr, py - pr, px + pr, py + pr, fill="#1a2238", outline="#2e3d63", width=2)

    yuzey = 378
    for vx, vw, vh in [(px - 150, 44, 24), (px + 135, 38, 20)]:
        tuval.create_polygon(
            vx - vw, yuzey + 12, vx - vw * 0.35, yuzey - vh,
            vx + vw * 0.35, yuzey - vh, vx + vw, yuzey + 12,
            fill="#27324d", outline=""
        )

    # Küçük Prens ve atkısı
    kx, ky = px - 38, yuzey - 4
    tuval.create_oval(kx - 7, ky - 46, kx + 7, ky - 32, fill="#e8d8b0", outline="")
    tuval.create_line(kx, ky - 32, kx, ky - 12, fill="#4c7c59", width=6)
    tuval.create_line(kx - 3, ky - 12, kx - 8, ky, fill="#e8d8b0", width=3)
    tuval.create_line(kx + 3, ky - 12, kx + 9, ky, fill="#e8d8b0", width=3)
    salinim = math.sin(t * 0.12) * 14
    tuval.create_line(kx + 2, ky - 29, kx + 24, ky - 34 + salinim * 0.4, kx + 46, ky - 28 + salinim, fill="#d94848", width=3, smooth=True)

    # Fanustaki gül
    gx, gy = px + 36, yuzey - 6
    fanus_ici = "#3a1628" if gul_acik else "#141d33"
    tuval.create_oval(gx - 28, gy - 68, gx + 28, gy + 6, fill=fanus_ici, outline="#7ec8e3", width=2)
    tuval.create_line(gx, gy - 4, gx, gy - 34, fill="#4fa36b", width=3)
    tuval.create_oval(gx - 10, gy - 22, gx, gy - 14, fill="#4fa36b", outline="")
    yaprak = "#ff5c8a" if gul_acik else "#d6336c"
    tuval.create_oval(gx - 11, gy - 48, gx + 11, gy - 28, fill=yaprak, outline="")
    tuval.create_oval(gx - 6, gy - 44, gx + 6, gy - 33, fill="#ff9ebb", outline="")
    gul_alan = (gx - 30, gy - 70, gx + 30, gy + 8)

    # Şapka / boa yılanı
    bx, by = 145, YUKSEKLIK - 96
    yilan_alan = (bx - 85, by - 45, bx + 85, by + 40)
    tuval.create_rectangle(*yilan_alan, outline="#2c3e66", dash=(4, 4))
    tuval.create_line(bx - 70, by + 16, bx - 35, by - 26, bx + 5, by - 26, bx + 35, by + 16, bx + 68, by + 16, fill="#cbd5e1", width=3, smooth=True)

    if yilan_ici:
        tuval.create_oval(bx - 24, by - 12, bx + 14, by + 12, fill="#f4a261", outline="#e76f51", width=2)
        tuval.create_oval(bx + 8, by - 14, bx + 24, by + 2, fill="#f4a261", outline="")
        tuval.create_line(bx + 22, by - 6, bx + 32, by + 4, fill="#f4a261", width=2)
        tuval.create_text(bx, by + 28, text="İçerideki fil", fill="#f4a261", font=("TkDefaultFont", 9))
    else:
        tuval.create_text(bx, by + 28, text="Şapka?", fill="#94a3b8", font=("TkDefaultFont", 9))

    tuval.create_text(GENISLIK // 2, YUKSEKLIK - 28, text=aktif_not, fill="#e2e8f0", font=("TkDefaultFont", 10), width=GENISLIK - 80, justify="center")


sayac = 0
for _ in range(3):
    yildiz_kaydir()


def kare():
    global sayac
    sayac += 1
    tuval.delete("all")

    for i, (x, y, r, faz, hiz) in enumerate(yildizlar):
        yeni_faz = faz + hiz
        yildizlar[i] = (x, y, r, yeni_faz, hiz)
        parlaklik = int(145 + 110 * math.sin(yeni_faz))
        renk = f"#{parlaklik:02x}{parlaklik:02x}ff"
        tuval.create_oval(x - r, y - r, x + r, y + r, fill=renk, outline="")

    if len(kayanlar) < 3 and random.random() < 0.08:
        yildiz_kaydir()

    kalan = []
    for k in kayanlar:
        k["iz"].append((k["x"], k["y"]))
        if len(k["iz"]) > 12:
            k["iz"].pop(0)
        k["x"] += k["vx"]
        k["y"] += k["vy"]
        k["omur"] -= 1

        for idx, (tx, ty) in enumerate(k["iz"]):
            oran = (idx + 1) / len(k["iz"])
            yaricap = max(1.0, oran * 3.0)
            ton = int(255 * oran)
            renk = f"#{ton:02x}{ton:02x}{min(255, ton + 35):02x}"
            tuval.create_oval(tx - yaricap, ty - yaricap, tx + yaricap, ty + yaricap, fill=renk, outline="")

        if k["omur"] > 0 and -50 < k["x"] < GENISLIK + 50 and k["y"] < YUKSEKLIK + 50:
            kalan.append(k)
    kayanlar[:] = kalan

    sahneyi_ciz(sayac)
    pencere.after(16, kare)


kare()
pencere.mainloop()