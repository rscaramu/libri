import matplotlib.pyplot as plt

MM = 1 / 25.4
W, H, m = 210, 297, 10             # A4 verticale e margine, in mm
dati = dict(titolo="SUPPORTO A L", autore="Nome Cognome",
            scala="1:1", tavola="01")

fig = plt.figure(figsize=(W * MM, H * MM))
ax = fig.add_axes([0, 0, 1, 1])
ax.set_xlim(0, W)
ax.set_ylim(0, H)
ax.axis("off")

def rett(x, y, w, h, spessore):
    ax.plot([x, x + w, x + w, x, x], [y, y, y + h, y + h, y],
            color="black", linewidth=spessore)

rett(m, m, W - 2 * m, H - 2 * m, 1.4)          # squadratura
x, y = W - m - 120, m                          # cartiglio 120 x 30
rett(x, y, 120, 30, 1.0)
rett(x, y, 120, 10, 0.5)
rett(x + 80, y, 40, 10, 0.5)
ax.text(x + 4, y + 16, dati["titolo"], fontsize=16, weight="bold")
ax.text(x + 4, y + 3.5, dati["autore"], fontsize=9)
ax.text(x + 84, y + 3.5,
        f'Scala {dati["scala"]}   Tav. {dati["tavola"]}', fontsize=9)

fig.savefig("tavola.pdf")
fig.savefig("figura.png", dpi=150)
