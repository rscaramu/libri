import random
import matplotlib.pyplot as plt

random.seed(3)
n = 24
disordine = 0.9                # spostamento massimo, in celle

fig, ax = plt.subplots(figsize=(4, 4))

for i in range(n):
    for j in range(n):
        k = disordine * i / n  # cresce da sinistra a destra
        x = i + 0.5 + random.uniform(-k, k)
        y = j + 0.5 + random.uniform(-k, k)
        ax.plot(x, y, "o", color="black", markersize=2.5)

ax.set_xlim(0, n)
ax.set_ylim(0, n)
ax.set_aspect("equal")
ax.axis("off")
fig.savefig("figura.png", dpi=300)
