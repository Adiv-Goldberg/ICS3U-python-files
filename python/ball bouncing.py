""" 
author: Adiv Goldberg
date:
program:
1)
"""
# import the pygame module
import pygame, math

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
class TRACK():
    def __init__(self, point1, point2):
        self.point1 = point1
        self.point2 = point2
        self.width = 0
        self.height = 0
        self.color = BLACK
        self.points = []
        self.thickness = 20
        
        
    def go(self):
        self.draw()
        
    def draw(self):
        line (screen, self.color, self.point1, self.point2, self.thickness)
        
class BALL():
    def __init__(self):
        self.x = 750
        self.y = 50
        self.r = 20
        self.gravity = 0.5
        self.speedY = 0
        self.speedX = 0
        self.maxSpeed = 20
        self.bounce_x = 1 #percentage
        self.bounce_y = 0.5
        
    def reset(self):
        self.__init__()
        
    def go(self):
        self.draw()
        self.move()
        
    def draw(self):
        circle(screen, RED, (self.x, self.y), self.r)  #draw ball
        
    def move(self):
        self.speedY += self.gravity #increase speed due to gravity
        
        if self.speedY > self.maxSpeed: #prevent from going too fast
            self.speedY = self.maxSpeed
            

        self.x += self.speedX #move in x direction
        self.y += self.speedY #move in y direction
        
        collide_index = -1  #which line does it collide with (if it does)     
        for i in range(len(tracks)): #iterate through all lines
            track = tracks[i]
            collide = circ_line((self.x , self.y), self.r, (track.point1, track.point2), track.thickness) #check if it collides with the line
            if collide:
                collide_index = i #store the index of the line it collides with
                break #break out of the loop if it collides with a line
        
        if not collide:
            return None #dont do next steps if no collision 
        
        while collide: # slowly move the ball out of the line reverse of how it got there
            self.x += self.speedX*-0.1
            self.y += self.speedY*-0.1
            collide = any(circ_line((self.x , self.y), self.r, (track.point1, track.point2), track.thickness) for track in tracks) #check for collison again
            
        self.x -= 1 * num_sign(self.speedX) #move the ball out of the line
        self.y -= 1 * num_sign(self.speedY)
          
        normal_angle = find_normal(tracks[collide_index].point1, tracks[collide_index].point2)
        dot = self.speedX * math.cos(normal_angle) + self.speedY * math.sin(normal_angle)
        self.speedX -= (1 + self.bounce_x) * dot * math.cos(normal_angle)
        self.speedY -= (1 + self.bounce_y) * dot * math.sin(normal_angle)                 

            
            
        
                
    
                


# your FUNCTIONS go here
#calculate distance between two points (x1,y1) and (x2,y2)
def distance(x1, y1, x2, y2):
    return ((x1-x2)**2 + (y1-y2)**2)**0.5

def closest_point(circle, line):
    """
    closest point on line segment to a circle's center
    """
    x1, y1 = line[0]
    x2, y2 = line[1]
    cx, cy = circle

    # Calculate the line segment vector and the vector from the line start to the circle center
    line_dx, line_dy = x2 - x1, y2 - y1
    to_circle_dx, to_circle_dy = cx - x1, cy - y1

    # Calculate the projection of the circle center onto the line segment
    line_length_squared = line_dx**2 + line_dy**2
    if line_length_squared == 0:  # Avoid division by zero for a degenerate line segment
        return (x1, y1)

    t = max(0, min(1, (to_circle_dx * line_dx + to_circle_dy * line_dy) / line_length_squared))
    closest_x = x1 + t * line_dx
    closest_y = y1 + t * line_dy

    return (closest_x, closest_y)

def num_sign(num):
    """
    returns 1 if num > 0, -1 if num < 0, 0 if num == 0
    """
    if num > 0:
        return 1
    elif num < 0:
        return -1
    else:
        return 0
    
def circ_line(circle, radius, line, thickness):
    """
    Check if a circle collides with a line segment.
    """
    cx, cy = circle

    # Find the closest point on the line to the circle's center
    closest_x, closest_y = closest_point((cx, cy), line)

    # Calculate the distance from the circle's center to the closest point
    dist = distance(cx, cy, closest_x, closest_y)

    # Check if the distance is less than or equal to the circle's radius + line thickness
    return dist <= radius + thickness*0.5

def find_normal(point1, point2):
    """
    find the normal vector of a line segment
    """
    x1, y1 = point1
    x2, y2 = point2
    
    if x1 == x2:
        return 0
    if y2 == y1:
        return math.pi / 2
    
    perp_slope = -1 / ((y2 - y1) / (x2 - x1))
    return math.atan2(perp_slope,1)

def not_start_labels():
    global font, tracks, current_track
    font = pygame.font.SysFont("Arial", 30)
    start_label = font.render("Press SPACE to start", True, BLACK)
    screen.blit(start_label, (10, 10))
    
    line_num = len(tracks) + 1
    point_num = len(current_track) + 1
    add_line_label = font.render(f"add line #{line_num}, point #{point_num}", True, BLACK)
    screen.blit(add_line_label, (10, 50))

def add_line():
    global tracks, current_track, xMouse, yMouse
    if len(current_track) < 2:
        current_track.append((xMouse, yMouse))
        circle(screen, BLACK, (xMouse, yMouse), 5)
        if len(current_track) == 2:
            tracks.append(TRACK(current_track[0], current_track[1]))
            current_track = []
    



# your GLOBAL variables go here
tracks = []
current_track = []
ball = BALL()

start = False
font = pygame.font.SysFont("None", 30)

reset_label = font.render("Press R to reset", True, BLACK)
# MAIN LOOP
pygame.display.set_caption("lesson:")
while not done:
    # makes the background the colour WHITE
    screen.fill(WHITE)

    xMouse, yMouse = pygame.mouse.get_pos()
    clicks = pygame.mouse.get_pressed()

    key = pygame.key.get_pressed()

    if start:
        ball.go()
        screen.blit(reset_label, (10, 30))

    else:
        not_start_labels()
        ball.draw()
    for track in current_track:
        circle(screen, BLACK, track, 5)
        
    for track in tracks:
        track.go()
        



    # this code allows you to close the window and end the program
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                if not start:
                    start = True
            if event.key == pygame.K_r:
                if start:
                    ball.reset()
                    tracks = []
                    current_track = []
                    start = False
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:
                add_line()
        if event.type == pygame.KEYUP:
            pass
        

    # this line draws everything into the window all at once
    pygame.display.flip()
    # this line limits the frames per second to 60
    clock.tick(60)
    
pygame.quit()