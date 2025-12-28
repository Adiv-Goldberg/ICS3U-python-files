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
r_circle = [300,5]
x_circle = [SCREEN_X/2,SCREEN_X/2]
y_circle = [SCREEN_Y/2,0]
v_circle = [-2,2]
x_rect = [100]
y_rect = [100]
h_rect = [200]
w_rect = [200]
v_rect = [1]
x_line = [100,100,500]
y_line = [0,600,100]
v_line = [3,1]
t_line = [25,1]
v_line[1] = int(input("enter the speed of the line down: "))


# MAIN LOOP
while not done:
    # makes the background the colour WHITE
    screen.fill(WHITE)

    xMouse, yMouse = pygame.mouse.get_pos()
    clicks = pygame.mouse.get_pressed()


    
    circle(screen,BLUE,(x_circle[0],y_circle[0]),r_circle[0],0)
    r_circle[0] += v_circle[0]
    if r_circle[0] <= 10:
        r_circle[0] = 10

    #1
    circle(screen,BLACK,(x_circle[1],y_circle[1]),(r_circle[1]),0)
    y_circle[1] += v_circle[1]
    if y_circle[1] >= SCREEN_Y - r_circle[1]:
        y_circle[1] = SCREEN_Y - r_circle[1]

    #2
    r_circle[1] += v_circle[1]/10
    if r_circle[1] >= 50:
        r_circle[1] = 50

    #3
    rect(screen,BLACK,(x_rect[0],y_rect[0],w_rect[0],h_rect[0]))

    if w_rect[0] >= 5:
        w_rect[0] -= v_rect[0]
        h_rect[0] += v_rect[0]

    #4
    x_rect[0] += 2*v_rect[0]
    y_rect[0] += 2*v_rect[0]

    if x_rect[0] + w_rect[0] >= SCREEN_X:
        x_rect[0] = SCREEN_X - w_rect[0]
        y_rect[0] -= 2*v_rect[0]

    if y_rect[0] + h_rect[0] >= SCREEN_Y:
        y_rect[0] = SCREEN_Y - h_rect[0]
        x_rect[0] -= 2*v_rect[0]

    #5
    line(screen,ORANGE,(x_line[0],0),(x_line[0],600),t_line[0])
        
    x_line[0] += v_line[0]
    
    if x_line[0] + t_line[0]*0.5 >= SCREEN_X or x_line[0] - t_line[0]*0.5 <= 0:
        v_line[0] *= -1

    #6
    line(screen,YELLOW,(100,y_line[2]),(500,y_line[2]),t_line[1])

    if t_line[1] <= 100:
        t_line[1] += 1

    #if y_line[2] + 0.5*t_line[1] <= SCREEN_Y:
        #y_line[2] += v_line[1]

    #7
    #in global vars
        
    #8
    y_line[2] += v_line[1]

    if y_line[2] + 0.5*t_line[1] >= SCREEN_Y or  y_line[2] - 0.5*t_line[1] <= 0:
        v_line[1] *= -1



    # this code allows you to close the window and end the program
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True

    # this line draws everything into the window all at once
    pygame.display.flip()
    # this line limits the frames per second to 60
    clock.tick(60)
    
pygame.quit()