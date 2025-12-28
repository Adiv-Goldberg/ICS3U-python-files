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
#give random circle values
def generate_circle(n_circles):
    r = [random.randint(10, 50) for _ in range(n_circles)]
    x = [random.randint(r[i], SCREEN_X-r[i]) for i in range(n_circles)]
    y = [random.randint(r[i], SCREEN_Y-r[i]) for i in range(n_circles)]
    xspeed = [random.randint(-5, 5) for _ in range(n_circles)]
    yspeed = [random.randint(-5, 5) for _ in range(n_circles)]
    return x, y, r, xspeed, yspeed

def draw_circles(circles):
    for i in range(len(circles[0])):
        circle(screen, BLACK, (circles[0][i], circles[1][i]), circles[2][i],3)
        
def draw_squares(circles):
    for i in range(len(circles[0])):
        rect(screen, BLACK, (circles[0][i]-circles[2][i], circles[1][i]-circles[2][i], 2*circles[2][i], 2*circles[2][i]), 3)
        
def move_circles(circles):
    global wall_hits,wall_hits_i
    for i in range(len(circles[0])):
        circles[0][i] += circles[3][i]
        circles[1][i] += circles[4][i]
        if circles[0][i] > SCREEN_X - circles[2][i] or circles[0][i] < circles[2][i]:
            circles[3][i] *= -1
            #play ping.wav
            ping.play()
            wall_hits += 1
            wall_hits_i[i] += 1
        if circles[1][i] > SCREEN_Y - circles[2][i] or circles[1][i] < circles[2][i]:
            circles[4][i] *= -1
            ping.play()
            wall_hits += 1
            wall_hits_i[i] += 1

def draw_labels(circles):
    for i in range(len(circles[0])):
        label1 = font1.render(str(i), True, BLACK)
        #draw top ceneter of circle
        screen.blit(label1, (circles[0][i]-0.5*label1.get_width(), circles[1][i]-circles[2][i]-label1.get_height()))
    for i in range(len(circles[0])):
        label2 = font1.render(str(circles[0][i]) + "," + str(circles[1][i]), True, BLACK)
        #draw top ceneter of circle
        screen.blit(label2, (circles[0][i]-0.5*label2.get_width(), circles[1][i]-0.5*label2.get_height()))

# your GLOBAL variables go here
ping = pygame.mixer.Sound("ping.wav")
N=10
circles = generate_circle(N)
wall_hits = 0
wall_hits_i = [0 for _ in range(N)]

font1 = pygame.font.SysFont(None, 36)

is_circle = True

# MAIN LOOP
pygame.display.set_caption("lesson 10 ball bouncing:")
while not done:
    # makes the background the colour WHITE
    screen.fill(WHITE)

    xMouse, yMouse = pygame.mouse.get_pos()
    clicks = pygame.mouse.get_pressed()

    key = pygame.key.get_pressed()


    # make 3 circles x,y,r xspeed,yspeed
    if is_circle:
        draw_circles(circles)
    else:
        draw_squares(circles)
    
    draw_labels(circles)   
    
    move_circles(circles)
    
    wall_hits_label = font1.render("Wall hits: " + str(wall_hits), True, BLACK)
    screen.blit(wall_hits_label, (10,10))
    
     




    






    # this code allows you to close the window and end the program
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                circles = generate_circle(N)
                wall_hits = 0
                wall_hits_i = [0 for _ in range(N)]
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:
                is_circle = not is_circle
        if event.type == pygame.KEYUP:
            pass
        

    # this line draws everything into the window all at once
    pygame.display.flip()
    # this line limits the frames per second to 60
    clock.tick(60)
    
pygame.quit()