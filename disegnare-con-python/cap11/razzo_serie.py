from PIL import Image
from razzo import P
from razzo_tavola import tavola

# Per ogni variante: solo le misure diverse dal modello
serie = {
    "A": dict(),
    "B": dict(ogiva=60, corpo=65),
    "C": dict(apertura=30, freccia=8, punta=22),
}

for sigla, modifiche in serie.items():
    p = dict(P, **modifiche)
    dati = dict(titolo=f"RAZZO TIPO {sigla}",
                autore="Nome Cognome", tavola=sigla)
    tavola(p, dati, f"razzo_{sigla}")
    print("salvata la tavola", sigla)

# Un provino con le tre tavole affiancate
fogli = [Image.open(f"razzo_{sigla}.png") for sigla in serie]
w, h = fogli[0].size
provino = Image.new("RGB", (3 * w + 80, h + 40), "gray")
for k, foglio in enumerate(fogli):
    provino.paste(foglio, (20 + k * (w + 20), 20))
provino.save("figura.png")
