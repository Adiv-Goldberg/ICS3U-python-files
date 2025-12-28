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
ORANGE = (255, 127, 0)
BROWN = (139, 69, 19)

# your FUNCTIONS go here


# your GLOBAL variables go here
x = random.randint(0,800)
y = random.randint(0,600)
r = random.randint(10,30)
c = [random.randint(0,255) for _ in range(3)]

x_list = [random.randint(0,800) for _ in range(10)]
y_list = [random.randint(0,600) for _ in range(10)]
r_list = [random.randint(10,30) for _ in range(10)]



# MAIN LOOP
while not done:
    # makes the background the colour WHITE
    screen.fill(WHITE)

    xMouse, yMouse = pygame.mouse.get_pos()
    clicks = pygame.mouse.get_pressed()


    


    #circle(screen,ORANGE,(400,300),300,25)
    #circle(screen,c,(x,y),r,0)
    #rect(screen,c,(100,100,300,50),10)

    #1
    #a
    circle(screen,GREEN,(400,300),50,5)
    #b
    circle(screen,BLUE,(400,300),25,0)
    #c
    rect(screen,(255,0,255),(300,200,200,200),8)

    #2
    #a
    circle(screen,c,(x,y),r,0)

    #3
    rect(screen,c,(x-r,y-r,2*r,2*r),2)

    #4
    for i in range(len(x_list)):
        circle(screen,BLACK,(x_list[i],y_list[i]),r_list[i],2)
        #5
        rect(screen,BLACK,(x_list[i]-r_list[i],y_list[i]-r_list[i],2*r_list[i],2*r_list[i]),2)
    
    #aol
    #1
    for i in range(0,400,50):
        circle(screen,BLACK,(400,300),i,2)
        rect(screen,BLACK,(400-i,300-i,2*i,2*i),2)
    #2
    

    

    # this code allows you to close the window and end the program
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True

    # this line draws everything into the window all at once
    pygame.display.flip()
    # this line limits the frames per second to 60
    clock.tick(60)
    
pygame.quit()