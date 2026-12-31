import numpy as np
import matplotlib.pyplot as plt

# Metà profilo, a destra dell'asse x = 50, dal basso verso l'alto
M = np.array([(50, 10), (68, 10), (78, 32), (72, 56),
              (60, 68), (62, 84), (68, 90), (50, 90)])

def rifletti(punti, x_asse):
    copia = punti.copy()
    copia[:, 0] = 2 * x_asse - copia[:, 0]
    return copia

S = rifletti(M, 50)

fig, ax = plt.subplots(figsize=(4, 4))
ax.plot(M[:, 0], M[:, 1], color="black", linewidth=1.6)
ax.plot(S[:, 0], S[:, 1], color="black", linewidth=1.6,
        linestyle="-")
ax.plot([50, 50], [4, 96], color="black", linewidth=0.5,
        linestyle=(0, (14, 3, 2, 3)))

ax.set_xlim(0, 100)
ax.set_ylim(0, 100)
ax.set_aspect("equal")
ax.axis("off")
fig.savefig("figura.png", dpi=300)
