import numpy as np
import matplotlib.pyplot as plt

# Una freccia come lista di vertici; l'ultimo ripete il primo
F = np.array([(0, 3), (8, 3), (8, 0), (14, 5),
              (8, 10), (8, 7), (0, 7), (0, 3)])

def trasla(punti, dx, dy):
    return punti + np.array([dx, dy])

fig, ax = plt.subplots(figsize=(4, 4))

for i in range(5):
    copia = trasla(F, 5 + 16 * i, 10 + 18 * i)
    ax.plot(copia[:, 0], copia[:, 1], color="black", linewidth=1.2)

ax.set_xlim(0, 100)
ax.set_ylim(0, 110)
ax.set_aspect("equal")
ax.axis("off")
fig.savefig("figura.png", dpi=300)
