# import the pygame module
import pygame, random

# will make it easier to use pygame functions
from pygame.draw import line, circle, rect
from random import randint

# initializes the pygame module
pygame.init()
SCREEN_X = 800
SCREEN_Y = 600

# creates a screen variable of size 800 x 600
screen = pygame.display.set_mode([SCREEN_X,SCREEN_Y])

# controls the main game while loop
done = False

# sets the frame rate of the program
clock = pygame.time.Clock()

# colour variables, (R, G, B) from 0-255
WHITE = (255,255,255)
BLACK = (0,0,0)
RED = (255,0,0)
GREEN = (0,255,0)
BLUE = (0,0,255)
YELLOW = (255, 255, 0)
CYAN = (0, 255, 255)
MAGENTA = (255, 0, 255)
ORANGE = (255, 127, 0)

# your FUNCTIONS go here


# your GLOBAL variables go here
radius = 50
r_circ = 100
x_circ = SCREEN_X*0.5
y_circ=SCREEN_Y*0.5
# MAIN LOOP
while not done:
    # makes the background the colour WHITE
    screen.fill(WHITE)

    xMouse, yMouse = pygame.mouse.get_pos()
    clicks = pygame.mouse.get_pressed()

    key = pygame.key.get_pressed()


    #1/2
    thickness = radius//5
    if clicks[0]:
        rect(screen,GREEN,(xMouse - radius,yMouse - radius,2*radius,2*radius),thickness)
        line(screen,BLACK,(xMouse + radius,yMouse),(xMouse - radius,yMouse),thickness)
        line(screen,BLACK,(xMouse,yMouse + radius),(xMouse,yMouse - radius),thickness)
        if radius <= 300:
            radius += 2
    if clicks[2]:
        rect(screen,GREEN,(xMouse - radius,yMouse - radius,2*radius,2*radius),thickness)
        line(screen,BLACK,(xMouse + radius,yMouse),(xMouse - radius,yMouse),thickness)
        line(screen,BLACK,(xMouse,yMouse + radius),(xMouse,yMouse - radius),thickness)
        if radius >= 10:
            radius -= 2

    #3
    if all(not x for x in clicks):
        pygame.mouse.set_visible(1)
    else:
        pygame.mouse.set_visible(0)
    if clicks[0]:
        circle(screen,BLUE,(xMouse,yMouse),30,5)
    if clicks[2]:
        rect(screen,BLUE,(xMouse - 30,yMouse - 30,2*30,2*30),5)
     
    #4/5/6
    circle(screen,BLACK,(x_circ,y_circ),r_circ,10)

    if clicks[0]:
        if r_circ < 150:
            r_circ += 2
        x_circ += 5
        if x_circ - r_circ >= SCREEN_X:
            x_circ = -r_circ
            r_circ = random.randint(20,80)
            y_circ = random.randint(50,550)

    if clicks[2]:
        if r_circ > 10:
            r_circ -= 2
        x_circ -= 5
        if x_circ + r_circ <= 0:
            x_circ = SCREEN_X + r_circ
            r_circ = random.randint(20,80)
            y_circ = random.randint(50,550)
    
    #7
    if clicks[0] and clicks[2]:
        y_circ -= 5
        if y_circ <= -r_circ:
            y_circ = SCREEN_Y + r_circ



    # this code allows you to close the window and end the program
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True

    # this line draws everything into the window all at once
    pygame.display.flip()
    # this line limits the frames per second to 60
    clock.tick(60)
    
pygame.quit()