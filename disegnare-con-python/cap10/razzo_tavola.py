import matplotlib.pyplot as plt
from razzo import P
from razzo_viste import viste

MM = 1 / 25.4
W, H, m = 210, 297, 10

def tavola(p, dati, nome):
    fig = plt.figure(figsize=(W * MM, H * MM))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, W)
    ax.set_ylim(0, H)
    ax.axis("off")

    def rett(x, y, w, h, s):
        ax.plot([x, x + w, x + w, x, x], [y, y, y + h, y + h, y],
                color="black", linewidth=s)
    rett(m, m, W - 2 * m, H - 2 * m, 1.4)          # squadratura
    x, y = W - m - 120, m                          # cartiglio
    rett(x, y, 120, 30, 1.0)
    rett(x, y, 120, 10, 0.5)
    ax.text(x + 4, y + 16, dati["titolo"], fontsize=16, weight="bold")
    ax.text(x + 4, y + 3.5, f'{dati["autore"]}   -   Scala 1:1'
            f'   -   Tav. {dati["tavola"]}', fontsize=9)

    viste(ax, p, 75, 152)                          # il disegno, 1:1
    for k, (voce, valore) in enumerate(p.items()): # tabella misure
        ax.text(150, 250 - 7 * k, f"{voce}: {valore} mm", fontsize=9)

    fig.savefig(nome + ".pdf")
    fig.savefig(nome + ".png", dpi=150)
    plt.close(fig)

if __name__ == "__main__":
    dati = dict(titolo="RAZZO MODELLO", autore="Nome Cognome",
                tavola="01")
    tavola(P, dati, "figura")
