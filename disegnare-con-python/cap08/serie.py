import numpy as np
import matplotlib.pyplot as plt

base = dict(lobi=8, anelli=3, onda=0.25, spessore=0.8)
serie = [
    base,
    dict(base, lobi=5),                 # copia con una voce diversa
    dict(base, anelli=7, spessore=0.4),
    dict(base, lobi=12, onda=0.5),
]

def motivo(ax, p):
    t = np.linspace(0, 2 * np.pi, 600)
    for g in range(1, p["anelli"] + 1):
        r = 30 * g / p["anelli"]
        r = r * (1 - p["onda"] + p["onda"] * np.cos(p["lobi"] * t))
        ax.plot(r * np.cos(t), r * np.sin(t),
                color="black", linewidth=p["spessore"])
    ax.set_xlim(-32, 32)
    ax.set_ylim(-32, 32)
    ax.set_aspect("equal")
    ax.axis("off")

fig, assi = plt.subplots(2, 2, figsize=(4, 4))
for ax, p in zip(assi.flat, serie):
    motivo(ax, p)
fig.savefig("figura.png", dpi=300)
