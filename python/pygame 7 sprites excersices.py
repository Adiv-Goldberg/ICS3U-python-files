""" 
a) Write it with “laoui” font, size 30, at (125, 125) in red
b) Write it with “vrinda” font, size 22, at (200,100) in blue
c) Write a program that writes the word “FONT” at a random location on the screen,
with a random size between 10 and 30. Any font of your choosing
d) Make a word follow the mouse cursor
e) Center the word on the mouse cursor by subtracting half the width and half the
height of the label. You can use label.get_width()/2 and label.get_height()/2
f) Write the word in 10 random locations (inside your while loop you will need a for
loop that does the label line and screen.blit lines). *** you will need to make lists
for your x[] and y[] random locations before the while loop.
g) Write any word in any set location with any font. Use the mouse left/right buttons
to shrink/grow the font between size 5-50. In order to do this, you will have to
create the font variable inside the while loop, and its size will be a variable.
"""

# import the pygame module
from tkinter import font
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
laoui_font = pygame.font.SysFont("laoui",30)

vrinda_font = pygame.font.SysFont("vrinda",22)

font1 = pygame.font.SysFont("vrinda",random.randint(10,30))
font1_loc = (random.randint(0,SCREEN_X), random.randint(0,SCREEN_Y))

font2 = pygame.font.SysFont("arial", 30)
font2_loc = (0,0)

font3 = pygame.font.SysFont("verdana", 20)
font3_loc = [[random.randint(0,SCREEN_X), random.randint(0,SCREEN_Y)] for _ in range(10)]

font4_s = 25
font4_loc = (SCREEN_X*0.5, SCREEN_Y*0.5)
word = "STEADY"

# MAIN LOOP
pygame.display.set_caption("lesson 7:")
while not done:
    # makes the background the colour WHITE
    screen.fill(WHITE)

    xMouse, yMouse = pygame.mouse.get_pos()
    clicks = pygame.mouse.get_pressed()

    key = pygame.key.get_pressed()


    
    #a
    laoui_label = laoui_font.render("Hello", True, RED)
    screen.blit(laoui_label, (125, 125))
    
    #b
    vrinda_label = vrinda_font.render("Hello", True, BLUE)
    screen.blit(vrinda_label, (200, 100))

    #c
    font1_label = font1.render("FONT", True, BLACK)
    screen.blit(font1_label, font1_loc)
    
    #d
    font2_label = font2.render("word", True, CYAN)
    screen.blit(font2_label, font2_loc)
    #font2_loc = (xMouse, yMouse)
    
    #e
    font2_loc = (xMouse - font2_label.get_width()*0.5, yMouse - font2_label.get_height()*0.5)

    #f
    for i in range(len(font3_loc)):
        font3_label = font3.render("word", True, GREEN)
        screen.blit(font3_label, font3_loc[i])

    #g
    font4 = pygame.font.SysFont("impact", font4_s)
    font4_label = font4.render(word, True, ORANGE)
    font4_loc = (SCREEN_X*0.5 - font4_label.get_width()*0.5, SCREEN_Y*0.5 - font4_label.get_height()*0.5)
    screen.blit(font4_label, font4_loc)
    if key[pygame.K_LEFT] and font4_s > 5:
        font4_s -= 1
        word = "SHRINK"
    elif key[pygame.K_RIGHT] and font4_s < 50:
        font4_s += 1
        word = "GROW"
    else:
        word = "STEADY"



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