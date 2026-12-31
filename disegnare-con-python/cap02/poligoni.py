import turtle

lati = 6
lato = 160

turtle.pensize(3)
turtle.penup()
turtle.goto(-lato / 2, -140)
turtle.pendown()

# Il gesto "avanti e gira" ripetuto una volta per ogni lato
for i in range(lati):
    turtle.forward(lato)
    turtle.left(360 / lati)

turtle.hideturtle()
turtle.done()
