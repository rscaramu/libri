from PIL import Image, ImageDraw

img = Image.new("L", (1200, 1200), 255)
d = ImageDraw.Draw(img)

# Rettangolo: angolo in alto a sinistra, angolo in basso a destra
d.rectangle([100, 100, 550, 450], outline=0, width=8)

# Rettangolo con gli angoli raccordati e l'interno grigio
d.rounded_rectangle([650, 100, 1100, 450], radius=60,
                    outline=0, width=8, fill=200)

# Ellisse: è inscritta nel riquadro indicato
d.ellipse([100, 600, 550, 1100], outline=0, width=8, fill=160)

# Poligono: una lista di vertici, chiuso automaticamente
triangolo = [(875, 600), (1100, 1100), (650, 1100)]
d.polygon(triangolo, outline=0, width=8, fill=230)

img.save("figura.png", dpi=(300, 300))
