import matplotlib.pyplot as plt

def quota(ax, x0, x1, y, y_pezzo):
    fuori = 2 if y > y_pezzo else -2
    for x in (x0, x1):                       # linee di riferimento
        ax.plot([x, x], [y_pezzo, y + fuori],
                color="black", linewidth=0.35)
    frecce = dict(arrowstyle="<|-|>", color="black",
                  linewidth=0.35, shrinkA=0, shrinkB=0)
    ax.annotate("", xy=(x0, y), xytext=(x1, y), arrowprops=frecce)
    ax.text((x0 + x1) / 2, y + 1.5, f"{x1 - x0}",
            ha="center", fontsize=8)

fig, ax = plt.subplots(figsize=(4, 4))
g = 55                                       # posizione del gradino

# Il pezzo: una piastra a gradino
xs = [10, 90, 90, g, g, 10, 10]
ys = [30, 30, 55, 55, 75, 75, 30]
ax.plot(xs, ys, color="black", linewidth=1.6)

quota(ax, 10, 90, 15, 30)                    # sotto il pezzo
quota(ax, 10, g, 88, 75)                     # sopra il pezzo

ax.set_xlim(0, 100)
ax.set_ylim(0, 100)
ax.set_aspect("equal")
ax.axis("off")
fig.savefig("figura.png", dpi=300)
