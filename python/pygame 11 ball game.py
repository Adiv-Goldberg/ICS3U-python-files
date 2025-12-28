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

# your FUNCTIONS go here

#calculate distance between two points (x1,y1) and (x2,y2)
def distance(x1, y1, x2, y2):
    return ((x1-x2)**2 + (y1-y2)**2)**0.5

# checks whether you clicked on the circle
def checkhit(circle_list:tuple): #circle is a tuple (x,y,r,speed)
    global xMouse, yMouse
    x, y, r, speed = circle_list
    return distance(x, y, xMouse, yMouse) < r

#checks if circle left screen
def checkmiss(circle_list:tuple): #circle is a tuple (x,y,r,speed)
    x, y, r, speed = circle_list
    return x + r < 0
    
# puts the circle a the right side of the screen, giving it a random y position and a random radius between 25-50, and a random speed (play around to get a good speed range)
def makenewcircle():
    global N_CIRCS, BLACK, BLUE, difficuty
    x = SCREEN_X
    r = random.randint(25-difficuty, 50)
    y = random.randint(r, SCREEN_Y - r)
    speed = random.randint(1, 5 + difficuty)
    if random.randint(1, 10 - int(difficuty*0.381)) == 1:
        color = BLACK
    else:
        color = BLUE
    return x, y, r, speed, color

# moves the circle
def movecircle(circle_list:tuple): #circle is a tuple (x,y,r,speed)
    global N_CIRCS
    x, y, r, speed = circle_list
    x -= speed
    return x,y,r,speed

# displays scores on screen
def displayscores():
    global hits, misses
    hits_label = font1.render("Hits: " + str(hits), True, BLACK)
    misses_label = font1.render("Misses: " + str(misses), True, BLACK)
    diffuculty_label = font1.render("Difficulty: " + str(difficuty), True, BLACK)
    clicks_label = font1.render("Clicks: " + str(mouse_clicks),True,BLACK)
    if mouse_clicks == 0:
        eff = 0
    else:
        eff = hits/mouse_clicks
    efficiancy_label = font1.render("efficiancy: " + str(round(eff*100,2)) + "%", True, BLACK)
    
    screen.blit(hits_label, (10, 10))
    screen.blit(misses_label, (10, 40))
    screen.blit(diffuculty_label, (10, 70))
    screen.blit(clicks_label, (10, 100))
    screen.blit(efficiancy_label, (10, 130))
    
#displays end of game screen
def displayfinalscores():
    final_hits_label = font2.render("Final Hits: " + str(hits), True, BLACK)
    final_misses_label = font2.render("Final Misses: " + str(misses), True, BLACK)
    play_again_label = font1.render("Press space key to play again", True, RED)
    
    screen.blit(final_hits_label, (SCREEN_X*0.5 - 0.5*final_hits_label.get_width(), SCREEN_Y*0.5 - 100))
    screen.blit(final_misses_label, (SCREEN_X*0.5 - 0.5*final_misses_label.get_width(), SCREEN_Y*0.5))
    screen.blit(play_again_label, (SCREEN_X*0.5 - 0.5*play_again_label.get_width(), SCREEN_Y*0.5 + 100))


# your GLOBAL variables go here
misses = 0
hits = 0
mouse_clicks = 0
difficuty = 0

START_N_CIRCS = 5
N_CIRCS = START_N_CIRCS
circleX = [0 for _ in range(N_CIRCS + 20)]
circleY = [0 for _ in range(N_CIRCS + 20 )]
circleRadius = [0 for _ in range(N_CIRCS + 20)]
circleSpeed = [0 for _ in range(N_CIRCS + 20)]
circleColor = [BLUE for _ in range(N_CIRCS + 20)]
for i in range(N_CIRCS):
    circleX[i], circleY[i], circleRadius[i], circleSpeed[i],circleColor[i] = makenewcircle()

font1 = pygame.font.SysFont(None, 36)
font2 = pygame.font.SysFont(None, 72)

ping = pygame.mixer.Sound("ping.wav")

# MAIN LOOP
pygame.display.set_caption("lesson:")
while not done:
    # makes the background the colour WHITE
    screen.fill(WHITE)

    xMouse, yMouse = pygame.mouse.get_pos()
    clicks = pygame.mouse.get_pressed()

    key = pygame.key.get_pressed()
    
    if hits < 10 and misses < 10:
        displayscores()
        for i in range(N_CIRCS):
            circle(screen, circleColor[i], (circleX[i], circleY[i]), circleRadius[i], 0)
            circleX[i], circleY[i], circleRadius[i], circleSpeed[i] = movecircle((circleX[i], circleY[i], circleRadius[i], circleSpeed[i]))

            if checkmiss((circleX[i], circleY[i], circleRadius[i], circleSpeed[i])):
                if circleColor[i] != BLACK:
                    misses += 1
                    ping.play()
                    screen.fill(RED)
                circleX[i], circleY[i], circleRadius[i], circleSpeed[i], circleColor[i] = makenewcircle()
    else:
        displayfinalscores()
       
    # this code allows you to close the window and end the program
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True
        if event.type == pygame.KEYDOWN:
            if hits >= 10 or misses >= 10:
                if event.key == pygame.K_SPACE:
                    hits = 0
                    misses = 0
                    mouse_clicks = 0
                    if difficuty < 20:
                        difficuty += 1
                    N_CIRCS = START_N_CIRCS + difficuty
                    for i in range(N_CIRCS):
                        circleX[i], circleY[i], circleRadius[i], circleSpeed[i], circleColor[i] = makenewcircle()
                
        if event.type == pygame.MOUSEBUTTONDOWN:
            if hits < 10 and misses < 10:
                if event.button == 1:
                    mouse_clicks += 1
                    for i in range(N_CIRCS):
                        if checkhit((circleX[i], circleY[i], circleRadius[i], circleSpeed[i])):
                            if circleColor[i] != BLACK:
                                hits += 1
                                ping.play()
                                circleX[i], circleY[i], circleRadius[i], circleSpeed[i], circleColor[i] = makenewcircle()
                            else:
                                misses = 10
                                screen.fill(BLACK)
        if event.type == pygame.KEYUP:
            pass
    

    # this line draws everything into the window all at once
    pygame.display.flip()
    # this line limits the frames per second to 60
    clock.tick(60)
    
pygame.quit()