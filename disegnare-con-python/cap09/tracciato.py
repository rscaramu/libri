import math
from PIL import Image, ImageDraw

# Tutti i punti della curva: una rosa polare
punti = []
for k in range(601):
    a = math.pi * k / 600
    r = 130 * math.cos(5 * a)
    punti.append((150 + r * math.cos(a), 150 + r * math.sin(a)))

fps, n = 12, 48
serie = []
for i in range(1, n + 1):
    t = i / n
    quanti = max(2, int(len(punti) * t))    # punti già tracciati
    img = Image.new("L", (300, 300), 255)
    d = ImageDraw.Draw(img)
    d.line(punti[:quanti], fill=0, width=3)
    x, y = punti[quanti - 1]                # la punta della penna
    d.ellipse([x - 6, y - 6, x + 6, y + 6], fill=0)
    serie.append(img)

serie[0].save("animazione.gif", save_all=True,
              append_images=serie[1:], duration=1000 // fps, loop=0)
