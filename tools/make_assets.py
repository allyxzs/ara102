#!/usr/bin/env python3
"""Gera assets/print.png e assets/demo.gif do ARA 102 com PIL,
refletindo a UI real: escuro teal com vidro, acento ciano, chips de
algoritmo e as barras de ordenação como herói."""
import os
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
FONTE = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FONTE_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
CIANO = (34, 211, 238)
TEAL = (45, 212, 191)

def f(tam, negrito=False):
    return ImageFont.truetype(FONTE_B if negrito else FONTE, tam)

# Estados do bubble sort na lista da demo (passos escolhidos).
ESTADOS = [
    ([42, 7, 19, 73, 3, 58, 25, 11], [0, 1], "1 / 45"),
    ([7, 19, 42, 3, 58, 25, 11, 73], [5, 6], "15 / 45"),
    ([7, 19, 3, 42, 25, 11, 58, 73], [2, 3], "23 / 45"),
    ([3, 7, 11, 19, 25, 42, 58, 73], [], "45 / 45"),
]

def cena(estado, w=1200, h=675):
    lista, comparando, passo = ESTADOS[estado]
    img = Image.new("RGB", (w, h))
    d = ImageDraw.Draw(img, "RGBA")
    for y in range(h):
        t = y / h
        d.line([(0, y), (w, y)], fill=(int(2 + 4 * t), int(20 + 28 * t), int(28 + 33 * t)))
    for (cx, cy, r) in [(w - 80, -60, 380), (30, h + 40, 340)]:
        for rr in range(r, 0, -16):
            d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], fill=(13, 148, 136, 10))
    d.text((w // 2, 42), "ARA 102 · FUNDAMENTOS & APRENDIZADO", font=f(15, True), fill=CIANO, anchor="mm")
    d.text((w // 2, 86), "Algoritmos Essenciais", font=f(50, True), fill=(236, 254, 255), anchor="mm")
    # chips
    nomes = ["Bubble", "Selection", "Insertion", "Merge", "Quick"]
    larguras = [d.textlength(n, font=f(16, True)) + 44 for n in nomes]
    x = (w - sum(larguras) - 12 * 4) / 2
    for i, (nome, larg) in enumerate(zip(nomes, larguras)):
        if i == 0:
            d.rounded_rectangle([x, 122, x + larg, 164], 21, fill=CIANO)
            d.text((x + larg / 2, 143), nome, font=f(16, True), fill=(3, 32, 43), anchor="mm")
        else:
            d.rounded_rectangle([x, 122, x + larg, 164], 21, fill=(255, 255, 255, 18),
                                outline=CIANO + (140,), width=2)
            d.text((x + larg / 2, 143), nome, font=f(16, True), fill=(165, 243, 252), anchor="mm")
        x += larg + 12
    # cartão palco
    d.rounded_rectangle([90, 188, 1110, 585], 28, fill=(255, 255, 255, 16),
                        outline=CIANO + (100,), width=2)
    base, maximo, altura_max = 500, 73, 250
    slot = (1110 - 90 - 80) / 8
    for i, v in enumerate(lista):
        cx = 130 + slot * i + slot / 2
        alt = max(16, int(v / maximo * altura_max))
        cor = (245, 158, 11) if i in comparando else TEAL
        if not comparando:
            cor = CIANO
        d.rounded_rectangle([cx - 38, base - alt, cx + 38, base], 12, fill=cor)
        d.text((cx, base - alt - 24), str(v), font=f(20, True), fill=(207, 250, 254), anchor="mm")
    d.line([(130, base + 2), (1070, base + 2)], fill=CIANO + (160,), width=3)
    # controles
    d.rounded_rectangle([330, 522, 520, 566], 22, fill=(255, 255, 255, 22),
                        outline=CIANO + (150,), width=2)
    d.text((425, 544), "← Anterior", font=f(16, True), fill=(165, 243, 252), anchor="mm")
    d.text((600, 544), passo, font=f(28, True), fill=CIANO, anchor="mm")
    d.rounded_rectangle([680, 522, 870, 566], 22, fill=CIANO)
    d.text((775, 544), "Próximo →", font=f(16, True), fill=(3, 32, 43), anchor="mm")
    d.text((w // 2, 630), "27 comparações · 15 trocas · tempo O(n²) — Bubble Sort na lista da demo",
           font=f(16), fill=(143, 199, 212), anchor="mm")
    return img

def main():
    os.makedirs(os.path.join(ROOT, "assets"), exist_ok=True)
    cena(3).save(os.path.join(ROOT, "assets", "print.png"))
    quadros = [cena(0), cena(1), cena(2), cena(3), cena(3)]
    quadros[0].save(os.path.join(ROOT, "assets", "demo.gif"), save_all=True,
                    append_images=quadros[1:], duration=[800, 700, 700, 1600, 400], loop=0)
    print("print.png e demo.gif gerados")

if __name__ == "__main__":
    main()
