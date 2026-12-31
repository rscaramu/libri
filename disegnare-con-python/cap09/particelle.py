import math
import matplotlib.pyplot as plt

poli = [(32, 50), (68, 50)]    # i punti che le attirano
forza = 1.2
spinta = 0.9                   # velocità iniziale, di lato
attrito = 0.98                 # velocità che resta a ogni passo

fig, ax = plt.subplots(figsize=(4, 4))

for k in range(60):            # sessanta particelle in cerchio
    a = 2 * math.pi * k / 60
    x, y = 50 + 48 * math.cos(a), 50 + 48 * math.sin(a)
    vx, vy = -spinta * math.sin(a), spinta * math.cos(a)
    xs, ys = [x], [y]
    for passo in range(90):
        for px, py in poli:
            dx, dy = px - x, py - y
            d2 = dx * dx + dy * dy + 60
            vx = vx + forza * dx / d2
            vy = vy + forza * dy / d2
        vx, vy = vx * attrito, vy * attrito
        x, y = x + vx, y + vy
        xs.append(x)
        ys.append(y)
    ax.plot(xs, ys, color="black", linewidth=0.5)

ax.set_aspect("equal")
ax.axis("off")
fig.savefig("figura.png", dpi=300)
