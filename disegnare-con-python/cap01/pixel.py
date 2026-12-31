from PIL import Image

# Un'immagine minuscola: 16 x 16 pixel in scala di grigi ("L")
img = Image.new("L", (16, 16), 255)        # 255 = bianco

# Diagonale: il pixel (0, 0) è in alto a sinistra
for i in range(16):
    img.putpixel((i, i), 0)                # 0 = nero

# Una riga orizzontale grigia alla quota y = 12
for x in range(4, 14):
    img.putpixel((x, 12), 128)

# Ingrandimento 60x senza sfumare: ogni pixel diventa un quadrato
grande = img.resize((960, 960), Image.NEAREST)
grande.save("figura.png")
