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

x_circle = SCREEN_X * 0.5
y_circle = SCREEN_Y * 0.5
r_circle = 50
v_circle = 2 * r_circle
v_h_circle = 3
v_r_circle = 3

# MAIN LOOP
while not done:
    # makes the background the colour WHITE
    screen.fill(WHITE)

    xMouse, yMouse = pygame.mouse.get_pos()
    clicks = pygame.mouse.get_pressed()


    circle(screen,BLACK,(x_circle,y_circle),r_circle,0)




    key = pygame.key.get_pressed() #a boolean list of the held state

    #1/2
    if key[pygame.K_UP]:
        y_circle -= v_h_circle
        if y_circle not in range(-r_circle,SCREEN_Y + r_circle):
            y_circle = SCREEN_Y + r_circle
    if key[pygame.K_DOWN]:
        y_circle += v_h_circle
        if y_circle not in range(-r_circle,SCREEN_Y + r_circle):
            y_circle = -r_circle
    if key[pygame.K_RIGHT]:
        x_circle += v_h_circle
        if x_circle not in range(-r_circle,SCREEN_X + r_circle):
            x_circle = -r_circle
    if key[pygame.K_LEFT]:
        x_circle -= v_h_circle
        if x_circle not in range(-r_circle,SCREEN_X + r_circle):
            x_circle = SCREEN_X + r_circle
    #3
    if key[pygame.K_SPACE]:
        r_circle += v_r_circle
        if r_circle * 2 not in range(50,min(SCREEN_X,SCREEN_Y)):
            v_r_circle *= -1
    #4
    #if key[pygame.K_r]:
        #x_circle = random.randint(r_circle,SCREEN_X - r_circle)
        #y_circle = random.randint(r_circle,SCREEN_Y - r_circle)





    # this code allows you to close the window and end the program
    for event in pygame.event.get():
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_w:
                y_circle -= v_circle
                if y_circle <= r_circle:
                    y_circle = r_circle
            if event.key == pygame.K_a:
                x_circle -= v_circle
            if event.key == pygame.K_s:
                y_circle += v_circle
            if event.key == pygame.K_d:
                x_circle += v_circle
            
            #4
            if event.key == pygame.K_r:
                x_circle = random.randint(r_circle,SCREEN_X - r_circle)
                y_circle = random.randint(r_circle,SCREEN_Y - r_circle)

        if event.type == pygame.QUIT:
            done = True

    # this line draws everything into the window all at once
    pygame.display.flip()
    # this line limits the frames per second to 60
    clock.tick(60)
    
pygame.quit()