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
is_dragged_circ = False
is_dragged_square = False

x_circ = SCREEN_X * 0.25
y_circ = SCREEN_Y * 0.5
r_circ = 50
r_square = 50
x_square = SCREEN_X * 0.75 - r_square
y_square = SCREEN_Y * 0.5 - r_square


# MAIN LOOP
while not done:
    # makes the background the colour WHITE
    screen.fill(WHITE)

    xMouse, yMouse = pygame.mouse.get_pos()
    clicks = pygame.mouse.get_pressed()

    key = pygame.key.get_pressed()


    

    circle(screen,BLUE,(x_circ,y_circ),r_circ)

    rect(screen,GREEN,(x_square,y_square,2*r_square,2*r_square))


    
    if is_dragged_circ:
        x_circ = xMouse - d_x_circ
        y_circ = yMouse - d_y_circ
    
    if x_circ >= SCREEN_X - r_circ:
        x_circ = SCREEN_X - r_circ
    if x_circ <= r_circ:
        x_circ = r_circ
    if y_circ >= SCREEN_Y - r_circ:
        y_circ = SCREEN_Y - r_circ
    if y_circ <= r_circ:
        y_circ = r_circ


    if is_dragged_square:
        x_square = xMouse - r_square
        y_square = yMouse - r_square

    if x_square <= 0:
        x_square = 0
    if x_square + r_square >= SCREEN_X:
        x_square = SCREEN_X - 2*r_square
    if y_square <= 0:
        y_square = 0
    if y_square + r_square >= SCREEN_Y:
        y_square = SCREEN_Y - 2*r_square
    

        

    if not clicks[0] and not clicks[2]:
        is_dragged_circ = False
        is_dragged_square = False



    # this code allows you to close the window and end the program
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True
        if event.type == pygame.KEYDOWN:
            pass
        if event.type == pygame.MOUSEBUTTONDOWN:
            if (xMouse - x_circ)**2 + (yMouse - y_circ)**2 <= r_circ ** 2:
                is_dragged_circ = True
                d_x_circ = xMouse - x_circ
                d_y_circ = yMouse - y_circ
            elif xMouse >= x_square and xMouse <= x_square + 2*r_square and yMouse >= y_square and yMouse <= y_square + 2*r_square:
                is_dragged_square = True
            
        if event.type == pygame.KEYUP:
            pass
        

    # this line draws everything into the window all at once
    pygame.display.flip()
    # this line limits the frames per second to 60
    clock.tick(60)
    
pygame.quit()