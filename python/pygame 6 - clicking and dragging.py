# import the pygame module
from tkinter import LEFT
from numpy import r_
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
x_circ = SCREEN_X * 0.5
y_circ = SCREEN_Y * 0.5
r_circ = 40
is_dragged = False


# MAIN LOOP
while not done:
    # makes the background the colour WHITE
    screen.fill(WHITE)

    xMouse, yMouse = pygame.mouse.get_pos()
    clicks = pygame.mouse.get_pressed()

    key = pygame.key.get_pressed()


    circle(screen,BLUE,(x_circ,y_circ),r_circ,0)


    
    if clicks[0] and is_dragged:
        x_circ = xMouse
        y_circ = yMouse
    
    if x_circ >= SCREEN_X - r_circ:
        x_circ = SCREEN_X - r_circ
    if x_circ <= r_circ:
        x_circ = r_circ
    if y_circ >= SCREEN_Y - r_circ:
        y_circ = SCREEN_Y - r_circ
    if y_circ <= r_circ:
        y_circ = r_circ

        

    if not clicks[0]:
        is_dragged = False
        




    





    # this code allows you to close the window and end the program
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True
        if event.type == pygame.KEYDOWN:
            pass
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button in [1,3]:
                if (xMouse - x_circ)**2 + (yMouse - y_circ)**2 <= r_circ ** 2:
                    is_dragged = True
        if event.type == pygame.KEYUP:
            pass

    # this line draws everything into the window all at once
    pygame.display.flip()
    # this line limits the frames per second to 60
    clock.tick(60)
    
pygame.quit()