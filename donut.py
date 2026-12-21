import turtle
a=turtle.Turtle()
for i in range(20000000000):
    for _ in range(20):
        a.forward(30)
        a.left(20)
        a.speed(5000)
        a.color("red")
        a.pensize(2)
    a.left(50)
    a.forward(100)
    a.color("red")
    a.pensize(2)
    for _ in range(20):
        a.forward(30)
        a.left(20)
        a.speed(5000)
        a.color("blue")
        a.pensize(2)
    a.speed(5000)
turtle.done()