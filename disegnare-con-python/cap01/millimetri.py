import matplotlib.pyplot as plt

MM = 1 / 25.4                      # un millimetro in pollici
foglio = 100                       # foglio quadrato da 100 mm

fig = plt.figure(figsize=(foglio * MM, foglio * MM))
ax = fig.add_axes([0, 0, 1, 1])    # gli assi coprono tutto il foglio
ax.set_xlim(0, foglio)             # 1 unità = 1 mm
ax.set_ylim(0, foglio)
ax.axis("off")

# Un quadrato di 50 mm esatti
ax.plot([25, 75, 75, 25, 25], [30, 30, 80, 80, 30],
        color="black", linewidth=1.5)

# Un righello: una tacca ogni 5 mm, più lunga ogni 10
for mm in range(0, 51, 5):
    lunga = 4 if mm % 10 == 0 else 2
    ax.plot([25 + mm, 25 + mm], [20, 20 - lunga],
            color="black", linewidth=0.6)
ax.text(50, 9, "50 mm", ha="center", fontsize=9)

fig.savefig("figura.png", dpi=300)
