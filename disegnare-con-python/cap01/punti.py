import matplotlib.pyplot as plt

punti = [(2, 2), (8, 2), (8, 6), (5, 9), (2, 6)]

fig, ax = plt.subplots(figsize=(4, 4))
ax.grid(True, color="gray", linewidth=0.5)

# Ogni punto: un cerchietto e la sua etichetta
for x, y in punti:
    ax.plot(x, y, "o", color="black")
    ax.text(x + 0.2, y + 0.3, f"({x}, {y})", fontsize=8)

# Per unire i punti servono la lista delle x e quella delle y;
# il primo punto è ripetuto in fondo per chiudere la figura
xs = [p[0] for p in punti] + [punti[0][0]]
ys = [p[1] for p in punti] + [punti[0][1]]
ax.plot(xs, ys, color="black", linewidth=1.5)

ax.set_xlim(0, 10)
ax.set_ylim(0, 10)
ax.set_aspect("equal")
fig.savefig("figura.png", dpi=300)
