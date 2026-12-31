from PIL import Image, ImageDraw

def lineare(t):
    return t

def dolce(t):                       # parte piano, accelera, frena
    return t * t * (3 - 2 * t)

fps, n = 12, 24
serie = []
for i in range(n):
    t = i / (n - 1)
    img = Image.new("L", (300, 300), 255)
    d = ImageDraw.Draw(img)
    for riga, curva in enumerate([lineare, dolce]):
        x = 40 + 220 * curva(t)     # il tempo deformato
        y = 100 + 100 * riga
        d.ellipse([x - 22, y - 22, x + 22, y + 22], fill=0)
    d.line([(40, 150), (260, 150)], fill=170, width=1)
    serie.append(img)

serie[0].save("animazione.gif", save_all=True,
              append_images=serie[1:], duration=1000 // fps, loop=0)
