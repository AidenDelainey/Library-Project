########
# Draw #
########

########## Import ##########
import turtle

########## List ###########
shapes = ["square", "circle", "triangle", "hexagon"]

########## varibles ###########
check = "Draw imported"

########## functions ###########
def draw_thing():
    for i in range(0, 4):
        turtle.forward(100)
        turtle.right(90)
    for i in range(0, 3):
        turtle.forward(100)
        turtle.right(120)
    for i in range(0,6):
        turtle.forward(50)
        turtle.right(60)
    for i in range(0,360):
        turtle.forward(1)
        turtle.right(1)
        
        
if __name__ == '__main__':
    print("Draw is alone")