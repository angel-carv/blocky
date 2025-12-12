import pygame
import sys

pygame.init()

# Window constants
WIDTH = 800
HEIGHT = 600

# Colors (RGB format)
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
BLUE = (0, 0, 255)
RED = (255, 0, 0)       
GREEN = (0, 255, 0)

# Frame rate
FPS = 60


class Player:
    #position, size, speed, color
    #needs to be able to handle input and draw onto screen. 
    #can use move(), draw(), get_rect(), reset()

    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.size = 50
        self.speed = 5
        self.color = BLUE
    
    def move(self, keys):
        if keys[pygame.K_w]:
            self.y -= self.speed
        if keys[pygame.K_s]:
            self.y += self.speed
        if keys[pygame.K_a]:
            self.x -= self.speed
        if keys[pygame.K_d]:
            self.x += self.speed

        if self.x < 0:
            self.x = 0
        if self.x > WIDTH - self.size:
            self.x = WIDTH - self.size
        if self.y < 0:
            self.y = 0
        if self.y > HEIGHT - self.size:
            self.y = HEIGHT - self.size

    def draw(self, screen):#(where to draw, color(x, y, width, height))
        pygame.draw.rect(screen, self.color, (self.x, self.y, self.size, self.size))

    def get_rect(self):
        return pygame.Rect(self.x, self.y, self.size, self.size)#need 2 self.size because Rect(x, y, width, height)
    
    def reset(self):
        #reset to starting position. 
        self.x = 400
        self.y = 300

class NPC:
    def __init__(self, x, y, name , message):
        self.x = x 
        self.y = y
        self.size = 50
        self.speed = 0
        self.color = GREEN
        self.name = name
        self.message = message
        self.is_talking = False
    
    def draw(self, screen):
        pygame.draw.rect(screen, self.color, (self.x, self.y, self.size, self.size))

    def get_rect(self):
        return pygame.Rect(self.x, self.y, self.size, self.size)        

#TODO potentially add wandering vs chasing. 
class Enemy:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.size = 60
        self.speed = 3
        self.color = RED

    def chase(self, player):
        if self.x < player.x:
            self.x += self.speed
        elif self.x > player.x:
            self.x -= self.speed
        if self.y < player.y:
            self.y += self.speed
        elif self.y > player.y:
            self.y -= self.speed

        if self.x < 0:
            self.x = 0
        if self.x > WIDTH - self.size:
            self.x = WIDTH - self.size
        if self.y < 0:
            self.y = 0
        if self.y > HEIGHT - self.size:
            self.y = HEIGHT - self.size

    def draw(self, screen):
        pygame.draw.rect(screen, self.color, (self.x, self.y, self.size, self.size))
    
    def get_rect(self):
        return pygame.Rect(self.x, self.y, self.size, self.size)#need 2 self.size because Rect(x, y, width, height)

class Game:
    #main game manager
    #handles window setup, game loop, events, updates, and drawing. 

    #set up screen, clock, running, starting player, and font for any text. 
    #needs event handler, update, draw
    def __init__(self):
        self.screen = pygame.display.set_mode((WIDTH,HEIGHT))
        pygame.display.set_caption("learning da game w classes.")

        self.clock = pygame.time.Clock()

        self.running = True

        self.player = Player(400, 300)

        self.font = pygame.font.Font(None, 30)

        self.enemy = Enemy(500, 300)

    def handle_events(self):

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                self.running = False
            
            # Check for key presses
            if event.type == pygame.KEYDOWN:
                # Can end game with ESC too
                if event.key == pygame.K_ESCAPE:
                    self.running = False

    def update(self):
        keys = pygame.key.get_pressed()
        #updates player's position. 
        self.player.move(keys)
        self.enemy.chase(self.player)

    def draw(self):
        self.screen.fill(BLACK)
        self.player.draw(self.screen)
        self.enemy.draw(self.screen)
        #render(text, smooth = true, color)
        text = self.font.render("am a square what should I do today?", True, WHITE)
        #blit(text, tuple(x, y))
        self.screen.blit(text, (10,10))
        pygame.display.flip()
    
    def run(self):
        """
        every frame we 
        1. check input
        2. update game state
        3.draw everything
        4. wait a bit (clock.tick)
        """

        while self.running:
            self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(FPS)

        pygame.quit()
        sys.exit()



#create game object. 
game = Game()
#run heem. 
game.run()