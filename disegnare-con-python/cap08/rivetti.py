import numpy as np
import matplotlib.pyplot as plt

def lungo(punti, passo):
    trovati = []
    for a, b in zip(punti[:-1], punti[1:]):       # lato per lato
        quanti = max(1, round(np.hypot(*(b - a)) / passo))
        for k in range(quanti):
            trovati.append(a + (b - a) * k / quanti)
    return np.array(trovati)

piastra = np.array([(10, 10), (90, 10), (90, 60), (60, 90),
                    (10, 90), (10, 10)])
# La linea dei rivetti, 6 unità all'interno del bordo
fila = np.array([(16, 16), (84, 16), (84, 57.5), (57.5, 84),
                 (16, 84), (16, 16)])
R = lungo(fila, 7)

fig, ax = plt.subplots(figsize=(4, 4))
ax.plot(piastra[:, 0], piastra[:, 1], color="black", linewidth=1.6)
ax.plot(R[:, 0], R[:, 1], "o", markersize=4,
        markerfacecolor="white", markeredgecolor="black")

ax.set_xlim(0, 100)
ax.set_ylim(0, 100)
ax.set_aspect("equal")
ax.axis("off")
fig.savefig("figura.png", dpi=300)
