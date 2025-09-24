import pgzrun

TITLE = "Rectangle pattern"
WIDTH = 600
HEIGHT = 600

width = WIDTH
height = HEIGHT - 400

def draw():
    global width, height
    for i in range(30):
        rect = Rect((0,0), (width, height))
        rect.center = 300,300
        screen.draw.rect(rect, (129, 164, 83))
        width = width - 10
        height = height + 10
       


pgzrun.go()