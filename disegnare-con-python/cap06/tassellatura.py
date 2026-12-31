import numpy as np
import matplotlib.pyplot as plt

# Il motivo, in una cella 10 x 10: mezzo quadrato
T = np.array([(0, 0), (10, 0), (0, 10)])

def posa(punti, quarti, dx, dy):
    # Ruota attorno al centro della cella, poi trasla
    a = np.radians(90 * quarti)
    M = np.array([[np.cos(a), -np.sin(a)],
                  [np.sin(a), np.cos(a)]])
    return (punti - 5) @ M.T + 5 + np.array([dx, dy])

fig, ax = plt.subplots(figsize=(4, 4))

for i in range(8):
    for j in range(8):
        regola = (i + j) % 4
        copia = posa(T, regola, 10 * i, 10 * j)
        ax.fill(copia[:, 0], copia[:, 1], color="black")

ax.set_xlim(0, 80)
ax.set_ylim(0, 80)
ax.set_aspect("equal")
ax.axis("off")
fig.savefig("figura.png", dpi=300)
