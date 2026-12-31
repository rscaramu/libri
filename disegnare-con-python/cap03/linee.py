from PIL import Image, ImageDraw

img = Image.new("L", (1200, 1200), 255)
d = ImageDraw.Draw(img)

# Sei linee orizzontali di spessore crescente
y = 150
for spessore in [2, 4, 8, 16, 32, 64]:
    d.line([(150, y), (1050, y)], fill=0, width=spessore)
    y = y + 110

# Una spezzata: più punti nella stessa lista
punti = [(150, 1050), (400, 850), (650, 1050),
         (900, 850), (1050, 970)]
d.line(punti, fill=0, width=40, joint="curve")

img.save("figura.png", dpi=(300, 300))
