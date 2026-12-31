import turtle

def petalo(raggio):
    # Due archi di 90 gradi: una foglia che si richiude su sé stessa
    for i in range(2):
        turtle.circle(raggio, 90)
        turtle.left(90)

def fiore(petali, raggio):
    for i in range(petali):
        petalo(raggio)
        turtle.left(360 / petali)

turtle.speed(0)
turtle.pensize(2)
fiore(8, 190)

# Lo stelo: verso il basso
turtle.setheading(270)
turtle.forward(280)

turtle.hideturtle()
turtle.done()
