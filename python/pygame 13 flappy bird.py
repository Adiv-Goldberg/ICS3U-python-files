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

class WALL():
    def __init__(self, index):
        global level
        self.index = index
        self.x = SCREEN_X*(1+0.5*index)
        self.g_height = randint(75, 200-level)
        self.y_top = randint(10, SCREEN_Y - self.g_height - 20)
        self.y_bottom = self.y_top + self.g_height
        self.w = 50
        self.v = 5
        
    def make_new(self):
        self.__init__(self.index)
        
    def go(self):
        self.draw()
        self.move()
        self.check_hit()
        rect(screen, GREEN, (0,SCREEN_Y - 10, SCREEN_X, 10), 0)

    def draw(self):
        rect(screen, BLACK, (self.x, 0, self.w, self.y_top), 0)
        rect(screen, BLACK, (self.x, self.y_bottom, self.w, SCREEN_Y), 0)

    def move(self):
        global score, is_game
        if is_game:
            self.x -= self.v
            if self.x < 0 - self.w:
                self.make_new()
                score += 1
            
    def check_hit(self):
        global bird, score, is_game, game_score
        is_collide = False
        if circle_rect_collision((bird.x, bird.y), bird.r, (self.x, 0, self.w, self.y_top)):
            is_collide = True
        if circle_rect_collision((bird.x, bird.y), bird.r, (self.x, self.y_bottom, self.w, SCREEN_Y)):
            is_collide = True
        if circle_rect_collision((bird.x, bird.y), bird.r, (0,SCREEN_Y - 10, SCREEN_X, 10)):
            is_collide = True
        
        if is_collide:
            is_game = False
            self.make_new()    
            bird.make_new()
            game_score = score
            
class BIRD():
    def __init__(self):
        self.x = 150
        self.y = SCREEN_Y * 0.5
        self.r = 20
        self.v = 0
        self.v_jump = -5.5
        self.gravity = 0.3
                
    def make_new(self):
        self.x = 150
        self.y = SCREEN_Y * 0.5
        self.r = 20
        self.v = 0
        
    def go(self):
        self.draw()
        self.move()
        
    def draw(self):
        circle(screen, RED, (self.x, self.y), self.r, 0)
        
    def move(self):
        global is_game
        if self.y < SCREEN_Y - self.r - 10 and is_game:
                self.v += self.gravity
                self.y += self.v
        
        if self.y < 0 + self.r:
            self.y = 0 + self.r
            self.v = 0
        
    def jump(self):
        global is_game
        if self.y > self.r and is_game:
            self.v = self.v_jump
        is_game = True

# your FUNCTIONS go here
#calculate distance between two points (x1,y1) and (x2,y2)
def distance(x1, y1, x2, y2):
    return ((x1-x2)**2 + (y1-y2)**2)**0.5

def circle_rect_collision(circle_center, circle_radius, rect):
    circle_x, circle_y = circle_center
    rect_x, rect_y, rect_width, rect_height = rect

    # Find the closest point on the rectangle to the circle
    closest_x = max(rect_x, min(circle_x, rect_x + rect_width))
    closest_y = max(rect_y, min(circle_y, rect_y + rect_height))

    return distance(circle_x, circle_y, closest_x, closest_y) <= circle_radius

def start_screen():
    global score, max_score, game_score, font
    if score > max_score:
        max_score = score
    
    score = 0
    info_label = font.render("Press SPACE or LEFT MOUSE to start", True, BLACK)
    screen.blit(info_label, (SCREEN_X*0.5 - info_label.get_width()*0.5, SCREEN_Y*0.5 - info_label.get_height()*0.5))
    display_score(game_score)
    
def display_score(score_type):
    global font, max_score
    score_label = font.render(f"Score: {score_type}", True, BLACK)
    max_score_label = font.render(f"Max Score: {max_score}", True, BLACK)
    screen.blit(score_label, (10, 10))
    screen.blit(max_score_label, (10, 60))
    

# your GLOBAL variables go here
max_level = 5
level = 0
n_walls = 1
walls = [WALL(i) for i in range(n_walls + max_level)]

bird = BIRD()

score = 0
max_score = 0
game_score = 0

is_game = False

font = pygame.font.SysFont("Arial", 50)

# MAIN LOOP
pygame.display.set_caption("lesson:")
while not done:
    # makes the background the colour WHITE
    screen.fill(WHITE)

    xMouse, yMouse = pygame.mouse.get_pos()
    clicks = pygame.mouse.get_pressed()

    key = pygame.key.get_pressed()


    if is_game:
        for wall in range(n_walls):
            walls[wall].go()
        bird.go()
        display_score(score)
    else:
        start_screen()
        
    level = int(score*0.2)
    n_walls = level + 1
    if level >= max_level:
        level = max_level


    






    # this code allows you to close the window and end the program
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                bird.jump()
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:
                bird.jump()
        if event.type == pygame.KEYUP:
            pass
        

    # this line draws everything into the window all at once
    pygame.display.flip()
    # this line limits the frames per second to 60
    clock.tick(60)
    
pygame.quit()