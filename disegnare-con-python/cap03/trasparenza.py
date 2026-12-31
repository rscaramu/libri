from PIL import Image, ImageDraw

# "RGBA": rosso, verde, blu e alfa (0 trasparente, 255 coprente)
base = Image.new("RGBA", (1200, 1200), "white")
opacita = 70

centri = [(450, 470), (750, 470), (600, 730)]
for cx, cy in centri:
    velo = Image.new("RGBA", base.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(velo)
    d.ellipse([cx - 300, cy - 300, cx + 300, cy + 300],
              fill=(0, 0, 0, opacita))
    base = Image.alpha_composite(base, velo)

# I contorni sopra a tutto, completamente coprenti
d = ImageDraw.Draw(base)
for cx, cy in centri:
    d.ellipse([cx - 300, cy - 300, cx + 300, cy + 300],
              outline="black", width=5)

base.convert("L").save("figura.png", dpi=(300, 300))
