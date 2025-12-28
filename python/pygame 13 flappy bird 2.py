from random import randint

import pygame, random, math                # imports pygame module
from pygame import MOUSEBUTTONDOWN
from pygame.draw import line, circle, rect      # will make it easier to use pygame functions

pygame.init()
screenX, screenY = (800,600)
screen = pygame.display.set_mode([screenX,screenY])     # creates a window of size 800 x 600
done = False                                    # this variable lets you quit the game by closing your window
clock = pygame.time.Clock()                     # this lets you adjust the speed of the program
pygame.display.set_caption(("Flappy Bird"))

WHITE = (255,255,255)
BLACK = (0,0,0)
RED = (255,0,0)
GREEN = (0,255,0)
BLUE = (0,0,255)


class BIRD():
    def __init__(self):
        self.x = 0
        self.y = 0
        self.radius = 0
        self.speedY = 0
        self.gravity = 0.3 # don't change
        self.jumpSpeed = -7 # don't change

    def makeNew(self):
        self.speedY = 0     # start off with zero falling speed
        self.radius = 20
        self.x = 100
        self.y = screenY*0.5

        # set the bird's initial position here

    def draw(self):
        # draw the bird, you can use just a circle, but feel free to animate when finished
        global bird_up_img, bird_down_img
        if self.speedY > 0:
            screen.blit(bird_up_img,(self.x-self.radius,self.y-self.radius))
        else:
            screen.blit(bird_down_img, (self.x-self.radius, self.y-self.radius))
        #circle(screen,RED,(self.x,self.y),self.radius)


    def move(self):
        # these lines add gravity. Don't change these
        global is_game
        if is_game:
            self.speedY += self.gravity
            self.y += self.speedY

        if self.y < self.radius and is_game:
            self.y = self.radius
            self.speedY = 0

        # check if the bird falls to the bottom of the screen and reset the game

    def flap(self):
        # call this method after a MOUSEBUTTONDOWN event
        global is_game
        if is_game:
            self.speedY = self.jumpSpeed
        is_game = True
        # nothing else


    def go(self):
        # draw the bird (call the function)
        # move the bird (call the function)
        self.draw()
        self.move()



class WALL():
    def __init__(self,ind):
        self.index = ind
        self.x = screenX
        self.gapHeight = 200        # don't change
        self.width = 60             # don't change, the width of the wall
        self.yTop = 0               # the top of the gap
        self.yBottom = 0            # the bottom of the gap, which is the top, minus the gap height
        self.speedX = 5            # how fast it moves horizontally. Don't change

    def makeNew(self):
        # initializes a wall at right side of screen
        # make a random y-location for yTop (top of the gap), then set yBottom appropriately
        # wall's gap must start somewhere between y = 0 and y = 600-self.gapHeight
        global score
        self.x = screenX
        self.yTop = randint(0,screenY-self.gapHeight)
        self.yBottom = self.yTop + self.gapHeight
        if score < 50:
            self.speedX = 5 + 0.1 * score
        else:
            self.speedX = 10

    def draw(self):
        # draw the wall with two rectangles.
        # One goes from the top of the screen to yTop
        # one goes from yBottom to the bottom of the screen
        global screenX,screenY, pipe_image
        pipe_top = pygame.transform.scale(pipe_image,(self.width,self.yTop))
        pipe_top_rotated = pygame.transform.rotate(pipe_top,180)
        pipe_bottom = pygame.transform.scale(pipe_image,(self.width,screenY-self.yBottom))

        screen.blit(pipe_top_rotated,(self.x,0,self.width,self.yTop))
        screen.blit(pipe_bottom,(self.x,self.yBottom,self.width,screenY))
        rect(screen,BLACK,(0,screenY - 10,screenX,10))

    def move(self):
        global score
        # moves the wall to the left side of screen at its speed
        # if it get's to the left side of the screen, add to the score, reset the wall
        self.x -= self.speedX

        if self.x <= - self.width:
            score += 1
            self.makeNew()


    def checkHit(self):
        # checks if the bird hits the wall
        # you'll have to see if (a) bird.x falls within the wall's width and (b) bird.y is above the top of the gap OR bird.y is below the bottom of the gap
        # if you it the bird, reset the game - call the newGame() function.
        global is_game, screenX,screenY, score, game_score
        
        is_hit = False
        if circle_rect_collision((bird.x,bird.y),bird.radius,(self.x,0,self.width,self.yTop)):
            is_hit = True
        elif circle_rect_collision((bird.x,bird.y),bird.radius,(self.x,self.yBottom,self.width,screenY)):
            is_hit = True
        elif circle_rect_collision((bird.x,bird.y),bird.radius,(0,screenY - 10,screenX,10)):
            is_hit = True
        if is_hit:
            is_game = False
            game_score = score
            score = 0
            self.makeNew()
            bird.makeNew()



    def go(self):
        self.move()
        self.draw()
        self.checkHit()

#functions
def distance(x1, y1, x2, y2):
    return ((x1 - x2) ** 2 + (y1 - y2) ** 2) ** 0.5


def circle_rect_collision(circle_center, circle_radius, rectangle):
    circle_x, circle_y = circle_center
    rect_x, rect_y, rect_width, rect_height = rectangle

    # Find the closest point on the rectangle to the circle
    closest_x = max(rect_x, min(circle_x, rect_x + rect_width))
    closest_y = max(rect_y, min(circle_y, rect_y + rect_height))

    return distance(circle_x, circle_y, closest_x, closest_y) <= circle_radius


def start_screen():
    global score, max_score, game_score, font
    if game_score > max_score:
        max_score = game_score
    info_label = font.render("Press SPACE or LEFT MOUSE to start", True, BLACK)
    screen.blit(info_label,
(screenX * 0.5 - info_label.get_width() * 0.5, screenY * 0.5 - info_label.get_height() * 0.5))
    display_score(game_score)


def display_score(score_type):
    global font, max_score
    score_label = font.render(f"Score: {score_type}", True, BLACK)
    max_score_label = font.render(f"Best Score: {max_score}", True, BLACK)
    screen.blit(score_label, (10, 10))
    screen.blit(max_score_label, (10, 60))




# global variables are here:
score = 0
max_score = 0
game_score = 0

bird = BIRD()
N_WALLS = 2
walls = [WALL(i) for i in range(N_WALLS)]
for wall in walls:
    wall.makeNew()
    wall.x += 0.5*wall.index*screenX
bird.makeNew()
is_game = False

font = pygame.font.SysFont("rockwell", 40)

#pipe: https://github.com/samuelcust/flappy-bird-assets/blob/master/sprites/pipe-green.png?raw=true
#background: https://i.imgur.com/ualKqT9.png
#downflap: https://github.com/samuelcust/flappy-bird-assets/blob/master/sprites/yellowbird-downflap.png?raw=true
#upflap: https://github.com/samuelcust/flappy-bird-assets/blob/master/sprites/yellowbird-upflap.png?raw=true

pipe_image = pygame.image.load("pipe.png").convert_alpha()
bg = pygame.image.load("background.png").convert_alpha()
bg_img = pygame.transform.scale(bg,(screenX,screenY))

bird_up =  pygame.image.load("upflap.png").convert_alpha()
bird_up_img = pygame.transform.scale(bird_up,(2*bird.radius,2*bird.radius))

bird_down =  pygame.image.load("downflap.png").convert_alpha()
bird_down_img = pygame.transform.scale(bird_down,(2*bird.radius,2*bird.radius))


# MAIN LOOP
while not done:  # a WHILE loop. PYGAME works by continuously looping and redrawing the screen
    # just like your TV refreshes the screen 60 times each second

    screen.blit(bg_img,(0,0))  # makes the background the colour WHITE

    if is_game:
        for wall in walls:
            wall.go()
        bird.go()
        display_score(score)
    else:
        start_screen()
        for wall in walls:
            wall.makeNew()
            wall.x += 0.5 * wall.index * screenX



    xMouse, yMouse = pygame.mouse.get_pos()
    clicks = pygame.mouse.get_pressed()


    ####################

    # end of your code #

    ####################

    # key functions                             # this code allows you to close the window and end the program
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True
        # check for MOUSEBUTTONDOWN
        if event.type == MOUSEBUTTONDOWN:
            if event.button == 1:
                bird.flap()
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                bird.flap()

    pygame.display.flip()  # this line draws everything into the window all at once
    clock.tick(60)  # this line limits the frames per second to 60

pygame.quit()
