import turtle

turtle.pensize(3)

# Spostamento a penna sollevata fino all'angolo in basso a sinistra
turtle.penup()
turtle.goto(-150, -150)
turtle.pendown()

# Primo lato e primo quarto di giro
turtle.forward(300)
turtle.left(90)
# Secondo lato
turtle.forward(300)
turtle.left(90)
# Terzo lato
turtle.forward(300)
turtle.left(90)
# Quarto lato: la penna torna al punto di partenza
turtle.forward(300)
turtle.left(90)

turtle.hideturtle()
turtle.done()
