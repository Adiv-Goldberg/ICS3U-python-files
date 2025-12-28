""" 
author: Adiv Goldberg
date:
program:
1)
"""
# import the pygame module
import pygame, random, math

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
#calculate distance between two points (x1,y1) and (x2,y2)
def distance(x1, y1, x2, y2):
    return ((x1-x2)**2 + (y1-y2)**2)**0.5


# your GLOBAL variables go here
c_circ = RED

x_circ = [SCREEN_X*0.25,SCREEN_X*0.75]
y_circ = [SCREEN_Y*0.5 for _ in range(2)]

vx_circ = [random.randint(1, 5) * random.choice([-1, 1]) for _ in range(2)]
vy_circ = [random.randint(1, 5) * random.choice([-1, 1]) for _ in range(2)]





# MAIN LOOP
pygame.display.set_caption("lesson:")
while not done:
    # makes the background the colour WHITE
    screen.fill(WHITE)

    xMouse, yMouse = pygame.mouse.get_pos()
    clicks = pygame.mouse.get_pressed()

    key = pygame.key.get_pressed()

    #1
    circle(screen,c_circ,(SCREEN_X*0.5,SCREEN_Y*0.5),50,0)
    
    
    #2
    for i in range(2):
        circle(screen,BLUE,(x_circ[i],y_circ[i]),50,0)
        circle(screen, BLACK, (x_circ[i], y_circ[i]), 50, 5)
        
        x_circ[i] += vx_circ[i]
        y_circ[i] += vy_circ[i]
        if x_circ[i] >= SCREEN_X - 50 or x_circ[i] <= 50:
            vx_circ[i] *= -1
        if y_circ[i] >= SCREEN_Y - 50 or y_circ[i] <= 50:
            vy_circ[i] *= -1
        # if collison
        if distance(x_circ[0], y_circ[0], x_circ[1], y_circ[1]) <= 100:
            # Calculate the angle of collision
            angle = math.atan2(y_circ[1] - y_circ[0], x_circ[1] - x_circ[0])
            
            


    for i in range(2):
        x_circ[i] += vx_circ[i]
        y_circ[i] += vy_circ[i]
        if x_circ[i] >= SCREEN_X - 50 or x_circ[i] <= 50:
            vx_circ[i] *= -1
        if y_circ[i] >= SCREEN_Y - 50 or y_circ[i] <= 50:
            vy_circ[i] *= -1
            
    





    # this code allows you to close the window and end the program
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True
        if event.type == pygame.KEYDOWN:
            pass
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:
                is_over_circle = distance(xMouse, yMouse, SCREEN_X*0.5, SCREEN_Y*0.5) < 50
                if is_over_circle:
                    c_circ = [random.randint(0,255) for _ in range(3)]
        if event.type == pygame.KEYUP:
            pass
        

    # this line draws everything into the window all at once
    pygame.display.flip()
    # this line limits the frames per second to 60
    clock.tick(60)
    
pygame.quit()