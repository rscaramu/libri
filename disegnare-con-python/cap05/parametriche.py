import numpy as np
import matplotlib.pyplot as plt

n = 12                                    # numero di segmenti
t = np.linspace(0, 2 * np.pi, n + 1)      # il parametro: un giro

fig, ax = plt.subplots(figsize=(4, 4))

# Circonferenza di raggio 40: x = r cos t, y = r sin t
x = 40 * np.cos(t)
y = 40 * np.sin(t)
ax.plot(x, y, color="black", linewidth=1.2,
        marker="o", markersize=3)

# Ellisse: stesso parametro, due raggi diversi
ax.plot(50 * np.cos(t), 20 * np.sin(t), color="black",
        linewidth=0.7, linestyle=(0, (6, 3)))

ax.set_xlim(-55, 55)
ax.set_ylim(-55, 55)
ax.set_aspect("equal")
ax.axis("off")
fig.savefig("figura.png", dpi=300)
