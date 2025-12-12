import pygame
import sys


#create game object. 
pygame.init()

#window size. 
WIDTH = 800
HEIGHT = 600

#variable to represent window.
#Everything drawn goes onto screen.
#returns a Surface object. Surface is just something you can draw on. 
# can add , pygame.FULLSCREEN RESIZEABLE OR NOFRAME. 
#takes tuples as arguements. 
screen = pygame.display.set_mode((WIDTH, HEIGHT))

pygame.display.set_caption("Learning da game")



#controls frame rate, measures fps, and time between frames. 
clock = pygame.time.Clock()


BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
BLUE = (0, 0, 255)
RED = (255, 0, 0)       
GREEN = (0, 255, 0)

#player start location
player_x = 400 
player_y = 300
#50x50 square.
PLAYER_SIZE = 50
#pixels per frame
player_speed = 5

#create game loop
#every frame 4 things happen. check input, update game state, draw everything on screep, wait a tiny bit(control speed.)
running = True

while running:
    #part 1: Event handling
    #grabs all events. 
    for event in pygame.event.get():
        #if they click the close window button then stop running. 
        if event.type == pygame.QUIT:
            running = False
        

        if event.type == pygame.KEYDOWN:
            #can end game with ESC too
            if event.key == pygame.K_ESCAPE:
                running = False


    #part 2 checking keyboard input. 
    #get_pressed() returns the state of all the keys. true if a key is held down false if not. 
    #keys are a dictionary. {pygame.K_w: true, pygame.K_a: False, }
    keys = pygame.key.get_pressed()

    #part 3 update player position. 
    #note: increase y, go down
    #increase x go right. 


    #300 - 5 = 295 new postion.
    if keys[pygame.K_w]: player_y -= player_speed

    if keys[pygame.K_s]: player_y += player_speed

    if keys[pygame.K_a]: player_x -= player_speed

    if keys[pygame.K_d]: player_x += player_speed


    #borders to keep square in box. 
    if player_x < 0:
        player_x = 0
    
    if player_x > WIDTH - PLAYER_SIZE:
        player_x = WIDTH - PLAYER_SIZE
    
    if player_y < 0:
        player_y = 0
    
    if player_y > HEIGHT - PLAYER_SIZE:
        player_y = HEIGHT - PLAYER_SIZE

    #part 4: drawing
    #order matters background first. then objects, then UI/text. 

    #1.) clear screen- removes previous frame. 
    screen.fill(BLACK)

    #2.) draw player. 
    pygame.draw.rect(screen, BLUE, (player_x, player_y, PLAYER_SIZE,PLAYER_SIZE))


    # Step 3: Add some text to show coordinates (helpful for learning!)
    font = pygame.font.Font(None, 30)  #uses pygames default font, 30 size in pixels

    # Smooth text (almost always what you want)
    text = font.render("I am a square what should I do today???", True, WHITE)

    # Blocky/pixelated text (retro style)
    #text = font.render("I am a square what should I do today???", False, WHITE)

    screen.blit(text, (10, 10))  # "blit" means "draw" for text/images (10,10 is position. )


    #step 4: show updated screen.
    # like flipping a new page. shows when you just drew.  
    pygame.display.flip()


    clock.tick(60)


#clean up
pygame.quit() #shuts down pygame. 
sys.exit() #exits program