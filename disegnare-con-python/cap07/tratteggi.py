import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

plt.rcParams["hatch.linewidth"] = 0.5     # spessore dei tratteggi

campioni = ["//", "\\\\", "xx", "++", "..", "oo",
            "||", "--", "//.."]

fig, ax = plt.subplots(figsize=(4, 4))
for i, motivo in enumerate(campioni):
    colonna, riga = i % 3, i // 3
    x, y = 6 + 31 * colonna, 68 - 31 * riga
    ax.add_patch(Rectangle((x, y), 26, 26, fill=False,
                           hatch=motivo, linewidth=1.2))

ax.set_xlim(0, 100)
ax.set_ylim(0, 100)
ax.set_aspect("equal")
ax.axis("off")
fig.savefig("figura.png", dpi=300)
