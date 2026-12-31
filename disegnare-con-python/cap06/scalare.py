import numpy as np
import matplotlib.pyplot as plt

# Una freccia come lista di vertici; l'ultimo ripete il primo
F = np.array([(0, 3), (8, 3), (8, 0), (14, 5),
              (8, 10), (8, 7), (0, 7), (0, 3)])

def scala(punti, k, centro=(0, 0)):
    return (punti - centro) * k + centro

fig, ax = plt.subplots(figsize=(4, 4))
centro = (7, 5)

for k in [0.5, 1, 1.5, 2, 2.5, 3]:
    copia = scala(F, k, centro)
    ax.plot(copia[:, 0], copia[:, 1], color="black", linewidth=1.2)
ax.plot(*centro, "+", color="black", markersize=10)

ax.set_xlim(-25, 45)
ax.set_ylim(-30, 40)
ax.set_aspect("equal")
ax.axis("off")
fig.savefig("figura.png", dpi=300)
