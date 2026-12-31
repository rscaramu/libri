import numpy as np
import matplotlib.pyplot as plt

def bezier(p0, p1, p2, p3, n=100):
    t = np.linspace(0, 1, n)[:, None]     # colonna di n valori
    return ((1 - t)**3 * p0 + 3 * (1 - t)**2 * t * p1
            + 3 * (1 - t) * t**2 * p2 + t**3 * p3)

# I quattro punti di controllo
P = np.array([(10, 20), (25, 85), (75, 90), (90, 25)])
curva = bezier(*P)

fig, ax = plt.subplots(figsize=(4, 4))
ax.plot(curva[:, 0], curva[:, 1], color="black", linewidth=1.6)

# Il poligono di controllo, con i nomi dei punti
ax.plot(P[:, 0], P[:, 1], color="gray", linewidth=0.5,
        linestyle=(0, (6, 3)), marker="o", markersize=4)
for i, (x, y) in enumerate(P):
    ax.text(x + 2, y + 2, f"P{i}", fontsize=8)

ax.set_xlim(0, 100)
ax.set_ylim(0, 100)
ax.set_aspect("equal")
ax.axis("off")
fig.savefig("figura.png", dpi=300)
