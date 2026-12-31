import matplotlib.pyplot as plt
from matplotlib.patches import Arc, Circle, Polygon, Rectangle

fig, ax = plt.subplots(figsize=(4, 4))
stile = dict(fill=False, edgecolor="black", linewidth=1.5)

# Rettangolo: angolo in basso a sinistra, larghezza, altezza
ax.add_patch(Rectangle((10, 60), 35, 25, **stile))

# Cerchio: centro e raggio
ax.add_patch(Circle((75, 72), 14, **stile))

# Poligono: lista di vertici, chiuso automaticamente
ax.add_patch(Polygon([(10, 15), (45, 15), (27, 45)], **stile))

# Arco: centro, larghezza, altezza, angolo iniziale e finale
ax.add_patch(Arc((75, 30), 40, 40, theta1=0, theta2=270,
                 color="black", linewidth=1.5))

ax.set_xlim(0, 100)
ax.set_ylim(0, 100)
ax.set_aspect("equal")
ax.axis("off")
fig.savefig("figura.png", dpi=300)
