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
c_circ = [random.randint(0,255) for _ in range(3)]
r_circ = random.randint(50,min(SCREEN_Y,SCREEN_X)*0.25)
y_circ = random.randint(r_circ,SCREEN_Y - r_circ)
x_circ = random.randint(r_circ,SCREEN_X - r_circ)
t_circ = random.randint(0,50)

c_line = [random.randint(0,255) for _ in range(3)]
y1_line = random.randint(0,SCREEN_Y)
y2_line = random.randint(0,SCREEN_Y)
x1_line = random.randint(0,SCREEN_X)
x2_line = random.randint(0,SCREEN_X)
t_line = random.randint(5,50)


# MAIN LOOP
while not done:
    # makes the background the colour WHITE
    screen.fill(WHITE)

    xMouse, yMouse = pygame.mouse.get_pos()
    clicks = pygame.mouse.get_pressed()
    


    
    circle(screen,c_circ,(x_circ,y_circ),r_circ,t_circ)
    line(screen,c_line,(x1_line,y1_line),(x2_line,y2_line),t_line)



    






    # this code allows you to close the window and end the program
    for event in pygame.event.get():
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_c:
                c_circ = [random.randint(0,255) for _ in range(3)]
                r_circ = random.randint(50,min(SCREEN_Y,SCREEN_X)*0.25)
                y_circ = random.randint(r_circ,SCREEN_Y - r_circ)
                x_circ = random.randint(r_circ,SCREEN_X - r_circ)
                t_circ = random.randint(0,25)
            
            if event.key == pygame.K_l:
                c_line = [random.randint(0,255) for _ in range(3)]
                y1_line = random.randint(0,SCREEN_Y)
                y2_line = random.randint(0,SCREEN_Y)
                x1_line = random.randint(0,SCREEN_X)
                x2_line = random.randint(0,SCREEN_X)
                t_line = random.randint(0,25)

        if event.type == pygame.QUIT:
            done = True

    # this line draws everything into the window all at once
    pygame.display.flip()
    # this line limits the frames per second to 60
    clock.tick(60)
    
pygame.quit()