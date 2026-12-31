import numpy as np
import matplotlib.pyplot as plt

k = 4                                     # frequenza dei petali
t = np.linspace(0, 2 * np.pi, 1000)

# Il raggio oscilla tra -45 e 45 mentre l'angolo fa un giro
r = 45 * np.cos(k * t)

fig, ax = plt.subplots(figsize=(4, 4))
ax.plot(r * np.cos(t), r * np.sin(t),
        color="black", linewidth=1.2)

# La circonferenza che contiene la rosa
ax.plot(45 * np.cos(t), 45 * np.sin(t), color="black",
        linewidth=0.5, linestyle=(0, (14, 3, 2, 3)))

ax.set_xlim(-55, 55)
ax.set_ylim(-55, 55)
ax.set_aspect("equal")
ax.axis("off")
fig.savefig("figura.png", dpi=300)
