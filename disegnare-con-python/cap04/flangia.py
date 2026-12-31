import math
import matplotlib.pyplot as plt

fori = 6
MISTA = dict(color="black", linewidth=0.5,
             linestyle=(0, (14, 3, 2, 3)))

fig, ax = plt.subplots(figsize=(4, 4))

# Contorno esterno e foro centrale
ax.add_patch(plt.Circle((0, 0), 45, fill=False, linewidth=1.6))
ax.add_patch(plt.Circle((0, 0), 12, fill=False, linewidth=1.6))

# Circonferenza dei centri e assi di simmetria, in linea mista
ax.add_patch(plt.Circle((0, 0), 30, fill=False, **MISTA))
ax.plot([-52, 52], [0, 0], **MISTA)
ax.plot([0, 0], [-52, 52], **MISTA)

# I fori, equidistanti sulla circonferenza di raggio 30
for i in range(fori):
    a = 2 * math.pi * i / fori
    x, y = 30 * math.cos(a), 30 * math.sin(a)
    ax.add_patch(plt.Circle((x, y), 5, fill=False, linewidth=1.6))

ax.set_xlim(-55, 55)
ax.set_ylim(-55, 55)
ax.set_aspect("equal")
ax.axis("off")
fig.savefig("figura.png", dpi=300)
