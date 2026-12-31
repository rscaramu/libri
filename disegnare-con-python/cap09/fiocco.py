import math
import matplotlib.pyplot as plt

livelli = 4                    # ripetizioni della regola
angolo = math.radians(60)      # apertura della punta
c, s = math.cos(angolo), math.sin(angolo)

def spezza(a, b, n):
    if n == 0:                 # caso base: segmento intatto
        return [a]
    dx = (b[0] - a[0]) / (2 + 2 * c)
    dy = (b[1] - a[1]) / (2 + 2 * c)
    p = (a[0] + dx, a[1] + dy)
    q = (p[0] + dx * c + dy * s, p[1] - dx * s + dy * c)
    r = (b[0] - dx, b[1] - dy)
    return (spezza(a, p, n - 1) + spezza(p, q, n - 1)
            + spezza(q, r, n - 1) + spezza(r, b, n - 1))

A, B, C = (0, 0), (100, 0), (50, 86.6)
punti = (spezza(A, B, livelli) + spezza(B, C, livelli)
         + spezza(C, A, livelli) + [A])

fig, ax = plt.subplots(figsize=(4, 4))
ax.plot(*zip(*punti), color="black", linewidth=0.8)
ax.set_aspect("equal")
ax.axis("off")
fig.savefig("figura.png", dpi=300)
