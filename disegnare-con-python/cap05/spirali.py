import numpy as np
import matplotlib.pyplot as plt

t = np.linspace(0, 6 * np.pi, 600)        # tre giri completi

fig, ax = plt.subplots(figsize=(4, 4))

# Archimede: il raggio è proporzionale all'angolo
r = 2.6 * t
ax.plot(r * np.cos(t), r * np.sin(t),
        color="black", linewidth=1.4)

# Logaritmica: il raggio cresce in modo esponenziale
r2 = 1.2 * np.exp(0.2 * t)
ax.plot(r2 * np.cos(t), r2 * np.sin(t), color="black",
        linewidth=0.7, linestyle=(0, (6, 3)))

ax.set_xlim(-55, 55)
ax.set_ylim(-55, 55)
ax.set_aspect("equal")
ax.axis("off")
fig.savefig("figura.png", dpi=300)
