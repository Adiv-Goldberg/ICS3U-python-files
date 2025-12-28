""" 
2) Download a new image. Load it into pygame. Give it a size of 150 x 150.
a. Make position variable x and y for it. Start it at (400, 300). Use keypressed() to make
the arrows keys move it up/down/left/right.
b.Make a name variable equal to your name. And make the name follow the image
underneath and centered.
3) While the user holds the left mouse, button increase each dimension of your image by + 1.
While they hold the right button, decrease the size by -1. You’ll need a variable to store
the size.
"""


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
smileyimg = pygame.image.load("smiley.png").convert_alpha()
font1 = pygame.font.SysFont("None", 36)
#2
smiley_x = 150
smiley_y = 150
#a
x = 400
y = 300


# MAIN LOOP
pygame.display.set_caption("lesson:")
while not done:
    # makes the background the colour WHITE
    screen.fill(WHITE)

    xMouse, yMouse = pygame.mouse.get_pos()
    clicks = pygame.mouse.get_pressed()

    key = pygame.key.get_pressed()
    
    #3
    smiley = pygame.transform.scale(smileyimg, (smiley_x, smiley_y))

    #2b
    adiv = font1.render("Adiv", True, BLACK)
    screen.blit(adiv, (x - 0.5*adiv.get_width(), y + 0.5*smiley.get_height()))
    
    #2a
    screen.blit(smiley, (x - 0.5*smiley.get_width(), y - 0.5*smiley.get_height()))
    if key[pygame.K_UP] and y > 0 + 0.5*smiley.get_height():
        y -= 5
    if key[pygame.K_DOWN] and y < SCREEN_Y - 0.5*smiley.get_height():
        y += 5
    if key[pygame.K_LEFT] and x > 0 + 0.5*smiley.get_width():
        x -= 5
    if key[pygame.K_RIGHT] and x < SCREEN_X - 0.5*smiley.get_width():
        x += 5
    
    #3
    if clicks[0] and smiley_x < 500:
        smiley_x += 1
        smiley_y += 1
    if clicks[2] and smiley_x > 10:
        smiley_x -= 1
        smiley_y -= 1
    




    






    # this code allows you to close the window and end the program
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True
        if event.type == pygame.KEYDOWN:
            pass
        if event.type == pygame.MOUSEBUTTONDOWN:
            pass
        if event.type == pygame.KEYUP:
            pass
        

    # this line draws everything into the window all at once
    pygame.display.flip()
    # this line limits the frames per second to 60
    clock.tick(60)
    
pygame.quit()