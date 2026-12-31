import matplotlib.pyplot as plt

fig, ax = plt.subplots(figsize=(4, 4))

# Griglia di costruzione: una linea sottile ogni 10 unità
for v in range(0, 101, 10):
    ax.plot([v, v], [0, 100], color="gray", linewidth=0.3)
    ax.plot([0, 100], [v, v], color="gray", linewidth=0.3)

# Una piastra 80 x 50 con un foro circolare
ax.plot([10, 90, 90, 10, 10], [25, 25, 75, 75, 25],
        color="black", linewidth=2)
foro = plt.Circle((50, 50), 15, fill=False, linewidth=2)
ax.add_patch(foro)

ax.set_xlim(-5, 105)
ax.set_ylim(-5, 105)
ax.set_aspect("equal")        # stessa scala su x e y
ax.axis("off")                # niente cornice né numeri
fig.savefig("figura.png", dpi=300)
