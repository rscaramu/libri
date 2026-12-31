import matplotlib.pyplot as plt

# Il foglio: 4 x 4 pollici
fig, ax = plt.subplots(figsize=(4, 4))

# Una linea dal punto (1, 1) al punto (9, 7)
ax.plot([1, 9], [1, 7], color="black", linewidth=2)

# Il campo visibile: da 0 a 10 in entrambe le direzioni
ax.set_xlim(0, 10)
ax.set_ylim(0, 10)
ax.set_aspect("equal")

fig.savefig("figura.png", dpi=300)
