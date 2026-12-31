import turtle

petali = 12
raggio = 110

turtle.speed(0)
turtle.pensize(2)

for i in range(petali):
    turtle.circle(raggio)             # una circonferenza completa
    turtle.left(360 / petali)         # poi si cambia direzione

turtle.hideturtle()
turtle.done()
