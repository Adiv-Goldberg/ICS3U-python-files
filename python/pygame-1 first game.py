# import the pygame module
import random
import pygame

# will make it easier to use pygame functions
from pygame.draw import line, circle, rect

# initializes the pygame module
pygame.init()

# creates a screen variable of size 800 x 600
screen = pygame.display.set_mode([800,600])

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

# your FUNCTIONS go here


# your GLOBAL variables go here
ROSE = (255, 29, 141)
thickness = random.randint(0,100)


# MAIN LOOP
while not done:
    # makes the background the colour WHITE
    screen.fill(WHITE)

    xMouse, yMouse = pygame.mouse.get_pos()
    clicks = pygame.mouse.get_pressed()


    #circle(screen,(255,0,0),(400,300),50,10)
    #line(screen, BLUE, (0, 0),(800,600), 5)
    #rect(screen, (0,0,0), (100, 200,200, 100), 0)

    #line(screen,color,(x1,y1),(x2,y2),thickness)




    #1
    line(screen,RED,(0,0),(800,600),20)
    line(screen,BLUE,(0,600),(800,0),20)
    
    #2
    line(screen,GREEN,(0,300),(800,300),20)
    line(screen,GREEN,(400,0),(400,600),20)

    #3
    line(screen,BLACK,(200,100),(600,100),20)
    line(screen,BLACK,(200,500),(600,500),20)
    line(screen,BLACK,(200,100),(200,500),20)
    line(screen,BLACK,(600,100),(600,500),20)

    #diamond
    line(screen,YELLOW,(200,300),(400,100),20)
    line(screen,YELLOW,(200,300),(400,500),20)
    line(screen,YELLOW,(400,100),(600,300),20)
    line(screen,YELLOW,(600,300),(400,500),20)

    #lines
    for i in range(8):
        line(screen,MAGENTA,(0+(i/8*800),0),(0+(i/8*800),600),20)        

    #grid
    for i in range(16):
        line(screen,MAGENTA,(0+(i/16*800),0),(0+(i/16*800),600),20) 


    # this code allows you to close the window and end the program
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True

    # this line draws everything into the window all at once
    pygame.display.flip()
    # this line limits the frames per second to 60
    clock.tick(60)
    
pygame.quit()