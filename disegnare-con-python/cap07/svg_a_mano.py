# Ogni riga è un elemento; il gruppo <g> dà lo stile a tutti
righe = [
    '<svg xmlns="http://www.w3.org/2000/svg"',
    '     width="100mm" height="100mm" viewBox="0 0 100 100">',
    '<g fill="none" stroke="black" stroke-width="0.5">',
    '<rect x="10" y="10" width="80" height="80"/>',
    '<circle cx="50" cy="50" r="30"/>',
    '<line x1="10" y1="10" x2="90" y2="90"/>',
    '<line x1="10" y1="90" x2="90" y2="10"',
    '      stroke-dasharray="3 1.5"/>',
    '</g>',
    '</svg>',
]

with open("figura.svg", "w", encoding="utf-8") as f:
    f.write("\n".join(righe))
