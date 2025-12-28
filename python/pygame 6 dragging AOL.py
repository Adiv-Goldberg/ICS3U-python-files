"""
Author: Adiv
date: 2025-02-28
program:
a) program that hides the mouse cursor and draws a 10-radius black circle of thickness 2 in
its place. If the left button is pressed, the circle should turn red and have a radius of 12. If the
right button is pressed, the circle should turn blue and have a radius of 8. If both buttons are
pressed at the same time, the circle should remain radius 10, turn green and be filled in.
b) draw a new circle black, radius 40, middle of screen, if the user clicks outside the circle the mouse cursor, same thing happens, if they click inside the circle, it drags and the cursor doesnt change
c) This program has 3 circles. Store their x, y, r, colour and dragged in lists. FOR loops to draw the circles, check if they are being clicked on, and dragging them. 
"""

# import the pygame module
from numpy import c_, r_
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
t_circ = 2
r_circ = 10
c_circ = BLACK

x_circ = SCREEN_X * 0.5
y_circ = SCREEN_Y * 0.5
is_dragged = False

x_circ_l = [200, 400, 600]
y_circ_l = [100 for _ in range(3)] 
r_circ_l = [50 for _ in range(3)] 
dragged_circ_l = [False, False, False]
c_circ_l = [BLACK, BLUE, RED]


# MAIN LOOP
while not done:
    # makes the background the colour WHITE
    screen.fill(WHITE)

    xMouse, yMouse = pygame.mouse.get_pos()
    clicks = pygame.mouse.get_pressed()

    key = pygame.key.get_pressed()
    
    
    

    #a/b
    pygame.mouse.set_visible(0)

    circle(screen,BLACK,(x_circ, y_circ),40,10)
    circle(screen,c_circ,(xMouse,yMouse),r_circ,t_circ)
    
    if (xMouse - x_circ)**2 + (yMouse - y_circ)**2 >= 40**2:
        if clicks[0] and clicks[2]:
            r_circ = 10
            c_circ = GREEN
            t_circ = 0
        elif clicks[0]:
            r_circ = 20
            c_circ = RED
            t_circ = 2
        elif clicks[2]:
            r_circ = 30
            c_circ = BLUE
            t_circ = 2
    if is_dragged:
        r_circ = 10
        c_circ = BLACK
        t_circ = 2
        x_circ = xMouse
        y_circ = yMouse
        
    if not any(clicks):
        is_dragged = False
        r_circ = 10
        c_circ = BLACK
        t_circ = 2
        
    #c
    for i in range(len(x_circ_l)):
        circle(screen,c_circ_l[i],(x_circ_l[i], y_circ_l[i]),r_circ_l[i],5)
        if dragged_circ_l[i]:
            x_circ_l[i] = xMouse
            y_circ_l[i] = yMouse
        if not any(clicks):
            dragged_circ_l[i] = False

    
    #a
    circle(screen,BLACK,(x_circ, y_circ),40,10)
    
    
   
   
    


    






    # this code allows you to close the window and end the program
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True
        if event.type == pygame.KEYDOWN:
            pass
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:
                if (xMouse - x_circ)**2 + (yMouse - y_circ)**2 <= 40 ** 2:
                    is_dragged = True
                else:
                    for i in range(len(x_circ_l)):
                        if (xMouse - x_circ_l[i])**2 + (yMouse - y_circ_l[i])**2 <= r_circ_l[i] ** 2:
                            if not any(dragged_circ_l[:i]):
                                dragged_circ_l[i] = True
        if event.type == pygame.KEYUP:
            pass
        

    # this line draws everything into the window all at once
    pygame.display.flip()
    # this line limits the frames per second to 60
    clock.tick(60)
    
pygame.quit()