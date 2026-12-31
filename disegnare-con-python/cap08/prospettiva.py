import matplotlib.pyplot as plt

fx, fy = 50, 60               # punto di fuga, sull'orizzonte
d = 3                         # distanza dell'osservatore, in quadri

fig, ax = plt.subplots(figsize=(4, 4))
ax.plot([0, 100], [fy, fy], color="black", linewidth=1.2)

# Linee di fuga: dal bordo inferiore al punto di fuga
for x in range(-200, 301, 20):
    ax.plot([x, fx], [0, fy], color="black", linewidth=0.5)

# Trasversali: il quadro numero k appare all'altezza fy * k / (k + d)
for k in range(18):
    y = fy * k / (k + d)
    ax.plot([0, 100], [y, y], color="black", linewidth=0.5)

ax.plot(fx, fy, "o", color="black", markersize=4)

ax.set_xlim(0, 100)
ax.set_ylim(0, 100)
ax.set_aspect("equal")
ax.axis("off")
fig.savefig("figura.png", dpi=300)
