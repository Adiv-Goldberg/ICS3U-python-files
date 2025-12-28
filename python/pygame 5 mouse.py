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
r_circ = 50


# MAIN LOOP
while not done:
    # makes the background the colour WHITE
    screen.fill(WHITE)

    xMouse, yMouse = pygame.mouse.get_pos()
    clicks = pygame.mouse.get_pressed()

    key = pygame.key.get_pressed()


    

    print(xMouse," ",yMouse)

    circle(screen,BLUE,(xMouse,yMouse),r_circ,0)


    """ 
    clicks = [true,false,false]
    false - not pressed
    true- pressed
    [left,middle(scroll wheel),right]
    """    
    print(clicks)

    if clicks[0]:
        rect(screen,GREEN,(xMouse-r_circ,yMouse-r_circ,2*r_circ,2*r_circ),r_circ//5)
        if r_circ <= 300:
            r_circ += 2
    if clicks[2]:
        rect(screen,GREEN,(xMouse-r_circ,yMouse-r_circ,2*r_circ,2*r_circ),r_circ//5)
        if r_circ >= 10:
            r_circ -= 2


    



    # this code allows you to close the window and end the program
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True

    # this line draws everything into the window all at once
    pygame.display.flip()
    # this line limits the frames per second to 60
    clock.tick(60)
    
pygame.quit()