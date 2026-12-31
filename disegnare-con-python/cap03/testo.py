from PIL import Image, ImageDraw, ImageFont

img = Image.new("L", (1200, 1200), 255)
d = ImageDraw.Draw(img)
grande = ImageFont.load_default(size=120)
piccolo = ImageFont.load_default(size=48)
titolo = "TAVOLA 1"
m = 40                                  # margine della cornice

# anchor "mm": il punto indicato è il centro del testo
d.text((600, 300), titolo, font=grande, fill=0, anchor="mm")

# Il rettangolo d'ingombro, allargato di m, diventa la cornice
x0, y0, x1, y1 = d.textbbox((600, 300), titolo, font=grande,
                            anchor="mm")
d.rectangle([x0 - m, y0 - m, x1 + m, y1 + m], outline=0, width=6)

# Tre allineamenti rispetto alla stessa verticale
d.line([(600, 520), (600, 1000)], fill=150, width=3)
d.text((600, 600), "finisce qui", font=piccolo, anchor="rm")
d.text((600, 760), "centrato", font=piccolo, anchor="mm")
d.text((600, 920), "comincia qui", font=piccolo, anchor="lm")

img.save("figura.png", dpi=(300, 300))
