"""
Author: Adiv
date: 2025-02-27
program:
1) draw a barbell using 2 circles and a line
2) space bar changes both circles to random color with keydown event
3) extension to 2, while loop to ensure circles have different colors
4) left mouse button moves left circle up, and right circle down at the same time, right button does, opposite
5) extension to 4, circles stop moving when difference in y is 300
6) if the key "g" is hit it generates new values for x1,y1,x2,y2 anywhere on the screen
7) draw a rectangle with x_rect y_rect, w_rect, h_rect the top corner is (300,200) and w = 200 and h=200 thickness is 0
8) keys a and s move the rectangle left and right when held down
9) make the rectangle stop moving when it hits the edge of the screen
10) rectangle continues moving down, when it goes fully off screen, loops back to the top
11) extension to 10, if the center of the rectangle is between 250,350 on the x-axis, fill it black, if the center is left, red. if its right, nlue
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

# your FUNCTIONS go here


# your GLOBAL variables go here
x1 = 100
y1 = SCREEN_Y * 0.5
x2 = SCREEN_X - 100
y2 = SCREEN_Y * 0.5
c_circ1 = RED
c_circ2 = RED
r_circ = 50

x_rect = 300
y_rect = 200
w_rect = 200
h_rect = 200
c_rect = BLACK



# MAIN LOOP
while not done:
    # makes the background the colour WHITE
    screen.fill(WHITE)

    xMouse, yMouse = pygame.mouse.get_pos()
    clicks = pygame.mouse.get_pressed()

    key = pygame.key.get_pressed()


    #1
    line(screen,RED,(x1,y1),(x2,y2),10) #draw line
    circle(screen,c_circ1,(x1,y1),r_circ,0) #draw circle on left of line
    circle(screen,c_circ2,(x2,y2),r_circ,0) #draw circle on right of line
    
    #2/3 in keydown
    
    #4/5
    if clicks[0]: #left mouse button
        if y1 - y2 > -300: #if left is less than 300 less than right
            y1 -= 3 #move left up
            y2 += 3 #move right down
    if clicks[2]: #right mouse button
        if y1 - y2 < 300: #if left is less than 300 more than right
            y1 += 3 #move left down
            y2 -= 3 #move right up
    
    #6 in keydown
    
    #7
    rect(screen,c_rect,(x_rect,y_rect,w_rect,h_rect),0) #draw rectangle
    
    #8
    if key[pygame.K_a]: #a key
        x_rect -= 3 #move left
    if key[pygame.K_s]: #s key
        x_rect += 3 #move right
    
    #9
    if x_rect < 0: #if left of rectangle is off screen
        x_rect = 0 #move it back to the edge
    if x_rect + w_rect > SCREEN_X: #if right of rectangle is off screen
        x_rect = SCREEN_X - w_rect #move it back to the edge
        
    #10
    y_rect += 5 #move rectangle down
    if y_rect > SCREEN_Y: #if rectangle is off screen on the bottom
        y_rect = -h_rect #move it back to the top
     
    #11
    if (x_rect + 0.5*w_rect) in range(250,350): #if center of rectangle is between 250 and 350
        c_rect = BLACK #fill it black
    elif x_rect + 0.5*w_rect < 250: #if center of rectangle is left of 250
        c_rect = RED #fill it red
    else: #if center of rectangle is right of 350
        c_rect = BLUE #fill it blue


    # this code allows you to close the window and end the program
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True
        if event.type == pygame.KEYDOWN: #key is pressed
        #2
            if event.key == pygame.K_SPACE: #space bar
                c_circ1 = random.choice([RED,GREEN,BLUE,BLACK]) #random color for left circle
                c_circ2 = random.choice([RED,GREEN,BLUE,BLACK]) #random color for right circle
                #3
                while c_circ1 == c_circ2: #while both circles are the same color
                    c_circ2 = random.choice([RED,GREEN,BLUE,BLACK]) #randomize right circle again
        #6
            if event.key == pygame.K_g: #g key
                x1 = random.randint(r_circ,SCREEN_X-r_circ) #random x for left
                x2 = random.randint(r_circ,SCREEN_X-r_circ) #random x for right
                y1 = random.randint(r_circ,SCREEN_Y-r_circ) #random y for left
                y2 = random.randint(r_circ,SCREEN_Y-r_circ) #random y for right
        if event.type == pygame.MOUSEBUTTONDOWN:
            pass
        if event.type == pygame.KEYUP:
            pass
        

    # this line draws everything into the window all at once
    pygame.display.flip()
    # this line limits the frames per second to 60
    clock.tick(60)
    
pygame.quit()