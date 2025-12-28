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
x_dist = 5
x1_line = SCREEN_X * 0.5
x2_line = SCREEN_X * 0.5
y_line = SCREEN_Y * 0.5
t_line = 5
v_line = 3
c1_circle = [random.randint(0,255) for _ in range(3)]
c2_circle = [random.randint(0,255) for _ in range(3)]
r_circle = 16
v_circle = 1



# MAIN LOOP
while not done:
    # makes the background the colour WHITE
    screen.fill(WHITE)

    xMouse, yMouse = pygame.mouse.get_pos()
    clicks = pygame.mouse.get_pressed()

    key = pygame.key.get_pressed()


    line(screen,BLACK,(x1_line + x_dist,y_line),(x2_line - x_dist,y_line),t_line)

    
    
    if x_dist <= SCREEN_X * 0.5:
        if key[pygame.K_RIGHT]:
            x_dist += v_line
    if x_dist >= 5:
        if key[pygame.K_LEFT]:
            x_dist -= v_line
    if t_line <= SCREEN_Y:
        if key[pygame.K_UP]:
            t_line += v_line
    if t_line >= 5:
        if key[pygame.K_DOWN]:
            t_line -= v_line


    circle(screen,c1_circle,(x1_line + x_dist,y_line),r_circle,0)
    circle(screen,c2_circle,(x1_line - x_dist,y_line),r_circle,0)

    if r_circle >= 25 or r_circle <= 5:
        v_circle *= -1
    
    r_circle += v_circle
    






    # this code allows you to close the window and end the program
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True

    # this line draws everything into the window all at once
    pygame.display.flip()
    # this line limits the frames per second to 60
    clock.tick(60)
    
pygame.quit()