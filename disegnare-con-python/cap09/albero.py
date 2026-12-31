import math
import random
import matplotlib.pyplot as plt

random.seed(5)
livelli = 10
apertura = 24                  # gradi tra ramo e ramo figlio
disturbo = 12                  # scarto casuale, in gradi

fig, ax = plt.subplots(figsize=(4, 4))

def ramo(x, y, gradi, lung, n):
    if n == 0:                 # caso base: il ramo finisce
        return
    x2 = x + lung * math.cos(math.radians(gradi))
    y2 = y + lung * math.sin(math.radians(gradi))
    ax.plot([x, x2], [y, y2], color="black", linewidth=0.45 * n,
            solid_capstyle="round")
    for verso in (-1, 1):      # due rami figli
        scarto = random.uniform(-disturbo, disturbo)
        ramo(x2, y2, gradi + verso * apertura + scarto,
             lung * 0.8, n - 1)

ramo(0, 0, 90, 20, livelli)

ax.set_aspect("equal")
ax.axis("off")
fig.savefig("figura.png", dpi=300)
