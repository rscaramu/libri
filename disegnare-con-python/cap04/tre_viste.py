import matplotlib.pyplot as plt

fig, ax = plt.subplots(figsize=(4, 4))
VISTA = dict(color="black", linewidth=1.4)
NASCOSTA = dict(color="black", linewidth=0.7, linestyle=(0, (6, 3)))
RICHIAMO = dict(color="gray", linewidth=0.25)

def linea(punti, dx, dy, stile):
    ax.plot([p[0] + dx for p in punti],
            [p[1] + dy for p in punti], **stile)

# base, profondità, altezza, spessore, gradino
b, p, h, s, g = 60, 40, 40, 15, 20

# Prospetto, in alto a sinistra: il profilo a L
L = [(0, 0), (b, 0), (b, s), (g, s), (g, h), (0, h), (0, 0)]
linea(L, 0, 55, VISTA)
# Pianta, sotto il prospetto: rettangolo e spigolo del gradino
linea([(0, 0), (b, 0), (b, p), (0, p), (0, 0)], 0, 0, VISTA)
linea([(g, 0), (g, p)], 0, 0, VISTA)
# Vista da sinistra: il piano basso è dietro, quindi nascosto
linea([(0, 0), (p, 0), (p, h), (0, h), (0, 0)], 75, 55, VISTA)
linea([(0, s), (p, s)], 75, 55, NASCOSTA)
# Linee di richiamo tra le viste
for x in (0, g, b):
    linea([(x, p), (x, 55)], 0, 0, RICHIAMO)
for z in (0, s, h):
    linea([(b, z), (75, z)], 0, 55, RICHIAMO)

ax.set_xlim(-10, 125)
ax.set_ylim(-20, 115)
ax.set_aspect("equal")
ax.axis("off")
fig.savefig("figura.png", dpi=300)
