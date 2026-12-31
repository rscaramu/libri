import random
import matplotlib.pyplot as plt

random.seed(7)                          # il seme: stesso disegno
n = 16
tratto = dict(color="black", linewidth=1.6,
              solid_capstyle="round")

fig, ax = plt.subplots(figsize=(4, 4))

for i in range(n):
    for j in range(n):
        if random.random() < 0.5:       # testa: diagonale che sale
            ax.plot([i, i + 1], [j, j + 1], **tratto)
        else:                           # croce: diagonale che scende
            ax.plot([i, i + 1], [j + 1, j], **tratto)

ax.set_xlim(0, n)
ax.set_ylim(0, n)
ax.set_aspect("equal")
ax.axis("off")
fig.savefig("figura.png", dpi=300)
