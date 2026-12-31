from PIL import Image, ImageDraw

def fotogramma(i, n, lato=300):
    # Il fotogramma i di n: un disco che attraversa il foglio
    img = Image.new("L", (lato, lato), 255)
    d = ImageDraw.Draw(img)
    t = i / (n - 1)                         # tempo da 0 a 1
    x = 40 + (lato - 80) * t                # interpolazione
    y = lato / 2
    d.ellipse([x - 25, y - 25, x + 25, y + 25], fill=0)
    return img

def provino(serie, colonne=4, m=10):
    w, h = serie[0].size
    righe = -(-len(serie) // colonne)       # divisione per eccesso
    foglio = Image.new("L", (colonne * (w + m) + m,
                             righe * (h + m) + m), 170)
    for k, f in enumerate(serie):
        foglio.paste(f, (m + (k % colonne) * (w + m),
                         m + (k // colonne) * (h + m)))
    return foglio

if __name__ == "__main__":
    n = 8
    serie = [fotogramma(i, n) for i in range(n)]
    provino(serie).save("figura.png")
