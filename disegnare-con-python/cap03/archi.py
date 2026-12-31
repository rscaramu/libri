from PIL import Image, ImageDraw

img = Image.new("L", (1200, 1200), 255)
d = ImageDraw.Draw(img)

inizio, fine = 30, 300        # gradi, in senso orario dalle ore 3

# Arco: solo il tratto di circonferenza
d.arc([80, 80, 560, 560], inizio, fine, fill=0, width=10)

# Corda: l'arco chiuso da un segmento
d.chord([640, 80, 1120, 560], inizio, fine,
        outline=0, width=10, fill=200)

# Settore: l'arco chiuso dai due raggi
d.pieslice([80, 640, 560, 1120], inizio, fine,
           outline=0, width=10, fill=200)

# Tanti archi brevi in fila: una circonferenza tratteggiata
for a in range(0, 360, 20):
    d.arc([640, 640, 1120, 1120], a, a + 10, fill=0, width=10)

img.save("figura.png", dpi=(300, 300))
