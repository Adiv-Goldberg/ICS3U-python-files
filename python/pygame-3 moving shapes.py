# import the pygame module
import pygame, random

# will make it easier to use pygame functions
from pygame.draw import line, circle, rect
from random import randint

# initializes the pygame module
pygame.init()

# creates a screen variable of size 800 x 600
screen = pygame.display.set_mode([800,600])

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
r_circle = randint(60,60)
x_circle = 0 - r_circle
y_circle = 300
v_circle = 5

radius = 100


# MAIN LOOP
while not done:
    # makes the background the colour WHITE
    screen.fill(WHITE)

    xMouse, yMouse = pygame.mouse.get_pos()
    clicks = pygame.mouse.get_pressed()


    


    circle(screen,BLUE,(x_circle,y_circle),r_circle,0)
    # move circle
    x_circle = (x_circle + v_circle) % (800 + r_circle)
    
    y_circle -= v_circle
    if y_circle <= 0 - r_circle: 
        y_circle = 600 + r_circle
    #if x_circle >= 800 - r_circle:
        #v_circle = 0
    
    circle(screen,BLACK, (400,300),radius,0)
    radius += 1
    if radius >= 600 * 0.5:
        radius = 600 * 0.5




    # this code allows you to close the window and end the program
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True

    # this line draws everything into the window all at once
    pygame.display.flip()
    # this line limits the frames per second to 60
    clock.tick(60)
    
pygame.quit()