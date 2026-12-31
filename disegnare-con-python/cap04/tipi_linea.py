import matplotlib.pyplot as plt

fig, ax = plt.subplots(figsize=(4, 4))

TRATTI = (0, (6, 3))               # tratto 6, vuoto 3
MISTA = (0, (14, 3, 2, 3))         # lungo, vuoto, breve, vuoto

# Nome, stile, spessore in punti
tipi = [
    ("contorno in vista", "-", 1.4),
    ("spigolo nascosto", TRATTI, 0.7),
    ("asse di simmetria", MISTA, 0.5),
    ("linea di quota", "-", 0.35),
    ("traccia di sezione", MISTA, 1.4),
]

y = 9
for nome, stile, spessore in tipi:
    ax.plot([0.5, 9.5], [y, y], color="black",
            linestyle=stile, linewidth=spessore)
    ax.text(0.5, y - 0.7, f"{nome}: {spessore} pt", fontsize=8)
    y = y - 2

ax.set_xlim(0, 10)
ax.set_ylim(-0.5, 10)
ax.axis("off")
fig.savefig("figura.png", dpi=300)
