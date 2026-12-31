import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon

passo, angolo = 3, 45          # distanza tra le linee, inclinazione

fig, ax = plt.subplots(figsize=(4, 4))

# La sezione da campire: una forma a C
C = [(15, 15), (85, 15), (85, 35), (40, 35),
     (40, 65), (85, 65), (85, 85), (15, 85)]
sagoma = Polygon(C, fill=False, linewidth=1.6)
ax.add_patch(sagoma)

# Parallele lunghe, ruotate, poi ritagliate sulla sagoma
a = np.radians(angolo)
ux, uy = np.cos(a), np.sin(a)             # direzione delle linee
for d in np.arange(-100, 100, passo):
    x, y = 50 - d * uy, 50 + d * ux       # un punto della linea
    riga, = ax.plot([x - 100 * ux, x + 100 * ux],
                    [y - 100 * uy, y + 100 * uy],
                    color="black", linewidth=0.35)
    riga.set_clip_path(sagoma)

ax.set_xlim(0, 100)
ax.set_ylim(0, 100)
ax.set_aspect("equal")
ax.axis("off")
fig.savefig("figura.png", dpi=300)
