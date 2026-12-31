from PIL import Image, ImageDraw

lato = 1200                 # dimensione finale in pixel
k = 4                       # fattore di sovracampionamento
u = lato * k / 1200         # unità: le misure sono pensate su 1200

# Si disegna su una tela k volte più grande...
img = Image.new("L", (lato * k, lato * k), 255)
d = ImageDraw.Draw(img)

def s(*valori):             # scala un elenco di misure
    return [v * u for v in valori]

# La pedina: testa, collare, corpo, base
d.ellipse(s(450, 150, 750, 450), fill=0)
d.rounded_rectangle(s(400, 430, 800, 500), radius=30 * u, fill=0)
d.polygon(s(520, 480, 680, 480, 800, 950, 400, 950), fill=0)
d.rounded_rectangle(s(300, 930, 900, 1060), radius=50 * u, fill=0)

# ...e la si riduce: i bordi vengono mediati e risultano lisci
img = img.resize((lato, lato), Image.LANCZOS)
img.save("figura.png", dpi=(300, 300))
