import math

# Una stella: dieci vertici a raggio alternato
punti = []
for i in range(10):
    r = 40 if i % 2 == 0 else 16
    a = math.radians(36 * i - 90)
    x, y = 50 + r * math.cos(a), 46 + r * math.sin(a)
    punti.append(f"{x:.2f},{y:.2f}")
stella = "M " + " L ".join(punti) + " Z"

# Una Bézier cubica: partenza, due maniglie, arrivo
onda = "M 5,92 C 30,74 70,110 95,92"

svg = f"""<svg xmlns="http://www.w3.org/2000/svg"
     width="100mm" height="100mm" viewBox="0 0 100 100">
<path d="{stella}" fill="lightgray"
      stroke="black" stroke-width="0.8"/>
<path d="{onda}" fill="none" stroke="black" stroke-width="0.8"/>
</svg>"""

with open("figura.svg", "w", encoding="utf-8") as f:
    f.write(svg)
