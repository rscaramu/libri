import numpy as np
import matplotlib.pyplot as plt

# Una freccia come lista di vertici; l'ultimo ripete il primo
F = np.array([(0, 3), (8, 3), (8, 0), (14, 5),
              (8, 10), (8, 7), (0, 7), (0, 3)])

def ruota(punti, gradi, centro=(0, 0)):
    a = np.radians(gradi)
    M = np.array([[np.cos(a), -np.sin(a)],
                  [np.sin(a), np.cos(a)]])
    return (punti - centro) @ M.T + centro

fig, ax = plt.subplots(figsize=(4, 4))
centro = (-6, 5)

for gradi in range(0, 360, 45):
    copia = ruota(F, gradi, centro)
    ax.plot(copia[:, 0], copia[:, 1], color="black", linewidth=1.2)
ax.plot(*centro, "+", color="black", markersize=10)

ax.set_xlim(-32, 20)
ax.set_ylim(-21, 31)
ax.set_aspect("equal")
ax.axis("off")
fig.savefig("figura.png", dpi=300)
