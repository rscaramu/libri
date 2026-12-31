import math
import random
import matplotlib.pyplot as plt

random.seed(4)
linee = 500
passi = 45                     # lunghezza di ogni linea

def direzione(x, y):           # un angolo per ogni punto
    return 2 * math.sin(x / 16) + 2 * math.cos(y / 13)

fig, ax = plt.subplots(figsize=(4, 4))

for k in range(linee):
    x, y = random.uniform(0, 100), random.uniform(0, 100)
    xs, ys = [x], [y]
    for passo in range(passi):
        a = direzione(x, y)
        x = x + 0.6 * math.cos(a)
        y = y + 0.6 * math.sin(a)
        xs.append(x)
        ys.append(y)
    ax.plot(xs, ys, color="black", linewidth=0.6)

ax.set_xlim(0, 100)
ax.set_ylim(0, 100)
ax.set_aspect("equal")
ax.axis("off")
fig.savefig("figura.png", dpi=300)
