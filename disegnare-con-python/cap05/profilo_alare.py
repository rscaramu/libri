import numpy as np
import matplotlib.pyplot as plt

m, p, s = 0.04, 0.4, 0.12      # il profilo NACA 4412
MISTA = (0, (14, 3, 2, 3))

# Ascisse lungo la corda, più fitte vicino ai due bordi
x = (1 - np.cos(np.linspace(0, np.pi, 80))) / 2

# Mezzo spessore
yt = 5 * s * (0.2969 * np.sqrt(x) - 0.1260 * x - 0.3516 * x**2
              + 0.2843 * x**3 - 0.1015 * x**4)
# Linea media: due archi di parabola raccordati in x = p
yc = np.where(x < p, m / p**2 * (2 * p * x - x**2),
              m / (1 - p)**2 * (1 - 2 * p + 2 * p * x - x**2))

fig, ax = plt.subplots(figsize=(4, 2))
ax.plot(x, yc + yt, color="black", linewidth=1.4)        # dorso
ax.plot(x, yc - yt, color="black", linewidth=1.4)        # ventre
ax.plot(x, yc, color="black", linewidth=0.5, linestyle=MISTA)
ax.plot([0, 1], [0, 0], color="gray", linewidth=0.35)    # corda

ax.set_xlim(-0.05, 1.05)
ax.set_ylim(-0.275, 0.275)
ax.set_aspect("equal")
ax.axis("off")
fig.savefig("figura.png", dpi=300)
