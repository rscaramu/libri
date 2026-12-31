import math
import numpy as np
import matplotlib.pyplot as plt

R, r, d = 48, 18, 14          # ruota fissa, ruota mobile, penna
giri = r // math.gcd(R, r)    # giri necessari per chiudere
t = np.linspace(0, 2 * np.pi * giri, 400 * giri)

# Il centro della ruota mobile gira; la penna gira al contrario
x = (R - r) * np.cos(t) + d * np.cos((R - r) / r * t)
y = (R - r) * np.sin(t) - d * np.sin((R - r) / r * t)

fig, ax = plt.subplots(figsize=(4, 4))
ax.plot(x, y, color="black", linewidth=1.0)

ax.set_xlim(-62, 62)
ax.set_ylim(-62, 62)
ax.set_aspect("equal")
ax.axis("off")
fig.savefig("figura.png", dpi=300)
