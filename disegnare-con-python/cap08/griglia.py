import matplotlib.pyplot as plt

n = 8                                   # celle per lato

fig, ax = plt.subplots(figsize=(4, 4))

for i in range(n):                      # colonne
    for j in range(n):                  # righe
        # La regola: un valore tra 0 e 1 calcolato dalla posizione
        v = (i + j) / (2 * n - 2)
        raggio = 0.05 + 0.42 * v
        disco = plt.Circle((i + 0.5, j + 0.5), raggio, color="black")
        ax.add_patch(disco)

ax.set_xlim(0, n)
ax.set_ylim(0, n)
ax.set_aspect("equal")
ax.axis("off")
fig.savefig("figura.png", dpi=300)
