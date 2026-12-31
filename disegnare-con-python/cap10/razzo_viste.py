import matplotlib.pyplot as plt
from razzo import P, VISTA, MISTA, profilo

FINE = dict(color="black", linewidth=0.35)

def pianta(ax, p, x0, y0):
    r = p["diametro"] / 2
    e = r + p["apertura"]                   # estremità delle alette
    ax.add_patch(plt.Circle((x0, y0), r, fill=False, linewidth=1.4))
    for dx, dy in ((1, 0), (0, 1), (-1, 0), (0, -1)):
        ax.plot([x0 + r * dx, x0 + e * dx],
                [y0 + r * dy, y0 + e * dy], **VISTA)
    ax.plot([x0 - e - 6, x0 + e + 6], [y0, y0], **MISTA)
    ax.plot([x0, x0], [y0 - e - 6, y0 + e + 6], **MISTA)

def quota_v(ax, y0, y1, x, x_pezzo):
    for y in (y0, y1):
        ax.plot([x_pezzo, x + 2], [y, y], **FINE)
    ax.annotate("", xy=(x, y0), xytext=(x, y1), arrowprops=dict(
        arrowstyle="<|-|>", shrinkA=0, shrinkB=0, **FINE))
    ax.text(x - 1.5, (y0 + y1) / 2, f"{y1 - y0:g}", rotation=90,
            va="center", ha="right", fontsize=7)

def viste(ax, p, x0, y0):
    r, c, e = p["diametro"] / 2, p["corpo"], p["apertura"]
    profilo(ax, p, x0, y0)
    pianta(ax, p, x0, y0 - r - e - 23)      # sotto il prospetto
    x = x0 + r + e + 14
    quota_v(ax, y0, y0 + c, x, x0 + r)
    quota_v(ax, y0 + c, y0 + c + p["ogiva"], x, x0)
    quota_v(ax, y0, y0 + c + p["ogiva"], x + 14, x)

if __name__ == "__main__":
    fig, ax = plt.subplots(figsize=(4, 4))
    viste(ax, P, 0, 0)
    ax.set_xlim(-118, 118)
    ax.set_ylim(-106, 130)
    ax.set_aspect("equal")
    ax.axis("off")
    fig.savefig("figura.png", dpi=300)
