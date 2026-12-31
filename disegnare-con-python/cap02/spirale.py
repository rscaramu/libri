import turtle

turtle.pensize(2)
passo = 5

for i in range(60):
    turtle.forward(passo)
    turtle.left(90)
    passo = passo + 5        # il prossimo tratto sarà più lungo

turtle.hideturtle()
turtle.done()
