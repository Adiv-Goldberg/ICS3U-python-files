""" 
author: Adiv goldberg
date: 2025-03-06
program
1) Write a program that draws a sprite in the center of the screen. When the left mouse button is held, the sprite moves left until it reaches the left edge of the screen and then stops. When the right mouse button is held, it moves right until it reaches the right edge of the screen and stops. At either edge, it should stop so that the entire sprite is still visible (e.g. half of it isn't off screen). When no buttons are pressed it should stay where it is (3/6)

2) Above the sprite and centered on it, write the user's name (4/6)

3) Add keyboard input such that when the user presses the "up" key, it increases the font size, and when they press "down" it decreases the font size. The possible range of font sizes should be 10-30 (5/6)

4) Add sound effects so that it plays a "bounce" sound when you click the mouse buttons (either one), and a "woosh" sound when you press up/down (6/6)

5) When the user hits "r" it should give the font a random size between 20-40 (you will have to reset the font variable in your main while loop) and give the label a random colour (+1)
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
ball_img_import = pygame.image.load("ball.png").convert_alpha()
ball_img = pygame.transform.scale(ball_img_import, (150,150))
ball_x = SCREEN_X * 0.5
ball_y = SCREEN_Y * 0.5

font_size = 20
font_color = BLACK

woosh = pygame.mixer.Sound("woosh.mp3")
bounce = pygame.mixer.Sound("bounce.wav")

# MAIN LOOP
pygame.display.set_caption("sound effects:")
while not done:
    # makes the background the colour WHITE
    screen.fill(WHITE)

    xMouse, yMouse = pygame.mouse.get_pos()
    clicks = pygame.mouse.get_pressed()

    key = pygame.key.get_pressed()
    
    #2
    font1 = pygame.font.SysFont("None", font_size)
    adiv = font1.render("Adiv", True, font_color)
    screen.blit(adiv, (ball_x - 0.5*adiv.get_width(), ball_y - 0.5*ball_img.get_height() - adiv.get_height()))
    
    #1
    screen.blit(ball_img, (ball_x - 0.5*ball_img.get_width(), ball_y - 0.5*ball_img.get_height()))
    if clicks[0] and ball_x - 0.5*ball_img.get_width() > 0:
        ball_x -= 5
    if clicks[2] and ball_x + 0.5*ball_img.get_width() < SCREEN_X:
        ball_x += 5
        
    #3
    if key[pygame.K_UP] and font_size < 30:
        font_size += 2
    if key[pygame.K_DOWN] and font_size > 10:
        font_size -= 2

    #4/5 (in keydowns)


    






    # this code allows you to close the window and end the program
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True
        if event.type == pygame.KEYDOWN:
            if event.key in [pygame.K_UP, pygame.K_DOWN]:
                woosh.play()
            if event.key == pygame.K_r:
                font_size = random.randint(20,40)
                font_color = [random.randint(0,255) for _ in range(3)]
        if event.type == pygame.MOUSEBUTTONDOWN:
            bounce.play()
        if event.type == pygame.KEYUP:
            pass
        

    # this line draws everything into the window all at once
    pygame.display.flip()
    # this line limits the frames per second to 60
    clock.tick(60)
    
pygame.quit()