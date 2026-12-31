import numpy as np
import matplotlib.pyplot as plt

# Tutte le misure del modello, in millimetri
P = dict(diametro=20, corpo=80, ogiva=35, radice=32,
         punta=14, apertura=22, freccia=24)
VISTA = dict(color="black", linewidth=1.4)
MISTA = dict(color="black", linewidth=0.5,
             linestyle=(0, (14, 3, 2, 3)))

def profilo(ax, p, x0=0, y0=0):
    r, c = p["diametro"] / 2, p["corpo"]
    t = np.linspace(0, 1, 40)               # ogiva: raggio parabolico
    ox, oy = r * (1 - t**2), c + p["ogiva"] * t
    xs = np.concatenate([[-r], -ox, ox[::-1], [r, -r]])
    ys = np.concatenate([[0], oy, oy[::-1], [0, 0]])
    ax.plot(x0 + xs, y0 + ys, **VISTA)
    ax.plot([x0 - r, x0 + r], [y0 + c, y0 + c], **VISTA)
    a = p["radice"] - p["freccia"]          # quota della punta aletta
    for lato in (-1, 1):                    # alette specchiate
        fx = np.array([r, r + p["apertura"], r + p["apertura"], r])
        fy = np.array([p["radice"], a, a - p["punta"], 0])
        ax.plot(x0 + lato * fx, y0 + fy, **VISTA)
    ax.plot([x0, x0], [y0 + a - p["punta"], y0 + p["radice"]],
            **VISTA)                        # aletta vista di taglio
    ax.plot([x0, x0], [y0 - 22, y0 + c + p["ogiva"] + 8], **MISTA)

if __name__ == "__main__":
    fig, ax = plt.subplots(figsize=(4, 4))
    profilo(ax, P)
    ax.set_xlim(-95, 95)
    ax.set_ylim(-25, 165)
    ax.set_aspect("equal")
    ax.axis("off")
    fig.savefig("figura.png", dpi=300)
