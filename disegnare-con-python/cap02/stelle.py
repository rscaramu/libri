import turtle

punte = 5
lato = 400

turtle.pensize(3)
turtle.penup()
turtle.goto(-lato / 2, 60)
turtle.pendown()

# A ogni punta la penna quasi torna indietro
for i in range(punte):
    turtle.forward(lato)
    turtle.right(180 - 180 / punte)

turtle.hideturtle()
turtle.done()
