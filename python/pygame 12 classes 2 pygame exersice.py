""" 
author: Adiv Goldberg
date:
program:
1)
"""
# import the pygame module
import pygame, random

# will make it easier to use pygame functions
from pygame.draw import line, circle, rect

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

#CLASSES

# your FUNCTIONS go here
#calculate distance between two points (x1,y1) and (x2,y2)
def distance(x1, y1, x2, y2):
    return ((x1-x2)**2 + (y1-y2)**2)**0.5

class BALL:
    def __init__(self):
        self.r = random.randint(30,60)
        self.x = random.randint(100,SCREEN_X-100)
        self.y = random.randint(100,500)
        self.c = BLACK
        self.vx = random.choice([i for i in range(-8, 9) if i != 0])
        self.vy = random.choice([i for i in range(-8, 9) if i != 0])

    def reset(self):
        self.__init__()
        
    def draw(self):
        #draws player on screen
        circle(screen,self.c,(self.x,self.y),self.r,0)
        
    def move(self):
        #moves player
        self.x += self.vx
        self.y += self.vy
        
        #edge detection
        if self.x + self.r >= SCREEN_X or self.x - self.r <= 0:
            self.vx *= -1
            
        if self.y + self.r >= SCREEN_Y or self.y - self.r <= 0:
            self.vy *= -1
        
    def go(self):
        #calls draw and move
        self.draw()
        self.move()


# your GLOBAL variables go here
N = 10
balls = [BALL() for _ in range(N)]


# MAIN LOOP
pygame.display.set_caption("lesson:")
while not done:
    # makes the background the colour WHITE
    screen.fill(WHITE)

    xMouse, yMouse = pygame.mouse.get_pos()
    clicks = pygame.mouse.get_pressed()

    key = pygame.key.get_pressed()


    
    [ball.go() for ball in balls]



    






    # this code allows you to close the window and end the program
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_r:
                for i in range(len(balls)):
                    balls[i].reset()
        if event.type == pygame.MOUSEBUTTONDOWN:
            pass
        if event.type == pygame.KEYUP:
            pass
        

    # this line draws everything into the window all at once
    pygame.display.flip()
    # this line limits the frames per second to 60
    clock.tick(60)
    
pygame.quit()