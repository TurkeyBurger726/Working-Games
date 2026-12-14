import sys
import pygame
import pygame.mixer

pygame.init()
pygame.mixer.init()
#-----------------------------------------------------# 

 #initializes the pygame library, allowing us to use its functions and features in our game.
SCREEN_WIDTH, SCREEN_HEIGHT = 800, 600
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Ben's Game")
background_image = pygame.image.load("adventuretime.jpg")
font = pygame.font.SysFont("Arial", 36) # Create a font object
welcome_text = font.render("Welcome to Ben's Game!", True, (255, 255, 255))
screen.blit(background_image, (0, 0))
screen.blit(welcome_text, (SCREEN_WIDTH // 2 - welcome_text.get_width() // 2, 20))


Potato_img = pygame.image.load("Potato.png").convert()
Potato_img.set_colorkey((255, 255, 255))
new_size = (50, 50)
Potato_img = pygame.transform.scale(Potato_img, new_size)
screen.blit(Potato_img, (100, 100)) # load an image of potato to the display at the coordinates (100, 100)
print("Welcome to Ben's Game!")
player_speed = 10 
keys = pygame.key.get_pressed()
running = True

player_1=Potato_img
bullet = Potato_img
player_x = 100
player_y = 100
player_speed = 10



if keys[pygame.K_w]:
    player_1 += player_speed
    
    player_1 = x1, y1 = 100, 100
player_1.get_position = x1 , y1 # get the current position of player 1


running = True
while running:
    print("Game is running...")
    if keys[pygame.K_ESCAPE]:
        running = False
        print("Exiting the game...")
while running == True:
    for event in pygame.event.get():
        clock = pygame.time.Clock()
        clock.tick(60)

y1 = 100
x1 = 100

keys = pygame.key.get_pressed()

if keys[pygame.K_UP]:
    if player_x > 0:
        player_x -= player_speed


    for event in pygame.event.get():
        if event.type == pygame.KEYDOWN: 
            if event.key ==pygame.K_ESCAPE:
                sys.exit()
                pygame.quit()
