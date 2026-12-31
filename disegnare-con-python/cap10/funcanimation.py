import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation, PillowWriter

fig, ax = plt.subplots(figsize=(3, 3))
ax.set_xlim(-1.15, 1.15)
ax.set_ylim(-1.15, 1.15)
ax.set_aspect("equal")
ax.axis("off")

t = np.linspace(0, 2 * np.pi, 400)
linea, = ax.plot([], [], color="black", linewidth=1.5)
n = 48

def aggiorna(i):
    fase = 2 * np.pi * i / n             # un giro in n fotogrammi
    linea.set_data(np.sin(3 * t + fase), np.sin(2 * t))
    return linea,

anim = FuncAnimation(fig, aggiorna, frames=n)
anim.save("animazione.gif", writer=PillowWriter(fps=24), dpi=100)
