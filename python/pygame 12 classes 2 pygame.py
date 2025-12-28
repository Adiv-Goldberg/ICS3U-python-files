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

#CLASSES

class PLAYER:
    def __init__(self,play_num):
        self.l = 50
        self.y = SCREEN_Y * 0.5
        self.v = 10
        self.level = 1
        self.num = play_num
        
        if play_num == 1:
            self.color = RED
            self.x = 100
        else:
            self.color = BLUE
            self.x = SCREEN_X - 100
        
    def draw(self):
        #draws player on screen
        rect(screen,self.color,(self.x-0.5*self.l,self.y-0.5*self.l,self.l,self.l),0)
        
    def move(self):
        #moves player
        if (key[pygame.K_RIGHT] and self.num == 1 or key[pygame.K_d] and self.num == 2) and self.x + 0.5*self.l < SCREEN_X:
            self.x += self.v
        if (key[pygame.K_LEFT] and self.num == 1 or key[pygame.K_a] and self.num == 2) and self.x - 0.5*self.l > 0:
            self.x -= self.v
        if (key[pygame.K_UP] and self.num == 1 or key[pygame.K_w] and self.num == 2) and self.y - 0.5*self.l > 0:
            self.y -= self.v
        if (key[pygame.K_DOWN] and self.num == 1 or key[pygame.K_s] and self.num == 2) and self.y + 0.5*self.l < SCREEN_Y: 
            self.y += self.v
        
    def go(self):
        self.draw()
        self.move()
            

# your FUNCTIONS go here
#calculate distance between two points (x1,y1) and (x2,y2)
def distance(x1, y1, x2, y2):
    return ((x1-x2)**2 + (y1-y2)**2)**0.5


# your GLOBAL variables go here
player1 = PLAYER(1)
player2 = PLAYER(2)


# MAIN LOOP
pygame.display.set_caption("lesson:")
while not done:
    # makes the background the colour WHITE
    screen.fill(WHITE)

    xMouse, yMouse = pygame.mouse.get_pos()
    clicks = pygame.mouse.get_pressed()

    key = pygame.key.get_pressed()


    player1.go()
    player2.go()






    # this code allows you to close the window and end the program
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True
        if event.type == pygame.KEYDOWN:
            pass
        if event.type == pygame.MOUSEBUTTONDOWN:
            pass
        if event.type == pygame.KEYUP:
            pass
        

    # this line draws everything into the window all at once
    pygame.display.flip()
    # this line limits the frames per second to 60
    clock.tick(60)
    
pygame.quit()