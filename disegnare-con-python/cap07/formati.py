import matplotlib.pyplot as plt

MM = 1 / 25.4
lato = 80                                   # foglio 80 x 80 mm

fig = plt.figure(figsize=(lato * MM, lato * MM))
ax = fig.add_axes([0, 0, 1, 1])
ax.set_xlim(0, lato)
ax.set_ylim(0, lato)
ax.axis("off")

# Cerchi concentrici distanti 2 mm, tratto da 0,5 punti
for r in range(2, 38, 2):
    ax.add_patch(plt.Circle((40, 40), r, fill=False, linewidth=0.5))
ax.plot([2, 78], [2, 78], color="black", linewidth=0.5)
ax.plot([2, 78], [78, 2], color="black", linewidth=0.5)

# Tre file dallo stesso disegno
fig.savefig("figura.svg")                   # vettoriale: web, plotter
fig.savefig("figura.pdf")                   # vettoriale: stampa
fig.savefig("figura.png", dpi=300)          # raster a 300 DPI
