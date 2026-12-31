import math
import matplotlib.pyplot as plt

denti = 12
passo = 360 / denti

# Un dente dentro il proprio passo: (angolo in gradi, raggio)
dente = [(0, 30), (0.25 * passo, 30), (0.35 * passo, 40),
         (0.65 * passo, 40), (0.75 * passo, 30)]

xs, ys = [], []
for i in range(denti):
    for angolo, raggio in dente:
        a = math.radians(angolo + i * passo)     # dente ruotato
        xs.append(raggio * math.cos(a))
        ys.append(raggio * math.sin(a))
xs.append(xs[0])                                 # chiusura
ys.append(ys[0])

fig, ax = plt.subplots(figsize=(4, 4))
ax.plot(xs, ys, color="black", linewidth=1.4)
ax.add_patch(plt.Circle((0, 0), 8, fill=False, linewidth=1.4))

ax.set_xlim(-45, 45)
ax.set_ylim(-45, 45)
ax.set_aspect("equal")
ax.axis("off")
fig.savefig("figura.png", dpi=300)
