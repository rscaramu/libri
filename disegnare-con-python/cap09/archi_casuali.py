import random
import numpy as np
import matplotlib.pyplot as plt

random.seed(6)
n = 14                         # tessere per lato

# Un quarto di cerchio di raggio mezzo, centrato nell'origine
t = np.linspace(0, np.pi / 2, 20)
u, v = 0.5 * np.cos(t), 0.5 * np.sin(t)
tratto = dict(color="black", linewidth=2.5)

fig, ax = plt.subplots(figsize=(4, 4))

for i in range(n):
    for j in range(n):
        if random.random() < 0.5:
            ax.plot(i + u, j + v, **tratto)
            ax.plot(i + 1 - u, j + 1 - v, **tratto)
        else:                  # la stessa tessera, ruotata
            ax.plot(i + 1 - u, j + v, **tratto)
            ax.plot(i + u, j + 1 - v, **tratto)

ax.set_xlim(0, n)
ax.set_ylim(0, n)
ax.set_aspect("equal")
ax.axis("off")
fig.savefig("figura.png", dpi=300)
