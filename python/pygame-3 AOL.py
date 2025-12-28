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

y_line = 100
v_line = 2
t_line = 1
v_line = random.randint(2,10)
r_line = 255
b_line = 0

# MAIN LOOP
while not done:
    # makes the background the colour WHITE
    screen.fill(WHITE)

    xMouse, yMouse = pygame.mouse.get_pos()
    clicks = pygame.mouse.get_pressed()


    #1 bullseye
    for i in range(50,401,50):
        circle(screen,BLACK,(SCREEN_X*0.5,SCREEN_Y*0.5),i,2)
        rect(screen,BLACK,(SCREEN_X*0.5-i,SCREEN_Y*0.5-i,2*i,2*i),2)

    #2
    line(screen,(r_line,0,b_line),(100,y_line),(500,y_line),t_line)

    if t_line <= 100:
        t_line += 1
    y_line += v_line

    if y_line + 0.5*t_line >= SCREEN_Y or  y_line - 0.5*t_line <= 0:
        v_line *= -1
        #v_line = 0 #for stopping

    
    r_line = 255*((SCREEN_Y - y_line)/SCREEN_Y)
    b_line = 255*((y_line)/SCREEN_Y)


    # this code allows you to close the window and end the program
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True

    # this line draws everything into the window all at once
    pygame.display.flip()
    # this line limits the frames per second to 60
    clock.tick(60)
    
pygame.quit()