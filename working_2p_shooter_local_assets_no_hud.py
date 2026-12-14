import pygame
import sys

pygame.init()
pygame.mixer.init()

SCREEN_WIDTH, SCREEN_HEIGHT = 800, 600
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.RESIZABLE)
pygame.display.set_caption("Ben's Game")

# =========================
# Load Assets
# =========================
background_image = pygame.image.load("adventuretime.jpg").convert()
font = pygame.font.SysFont("Arial", 36)

new_size = (50, 50)

# Player 1
potato_img = pygame.image.load("Potato.png").convert()
potato_img.set_colorkey((255, 255, 255))
potato_img = pygame.transform.scale(potato_img, new_size)

# Player 2
mashed_potato_img = pygame.image.load("mashedpotatoes.jpg").convert()
mashed_potato_img.set_colorkey((255, 255, 255))
mashed_potato_img = pygame.transform.scale(mashed_potato_img, new_size)

# Bullets
bullet_image = pygame.image.load("potato.png").convert()
bullet_image.set_colorkey((255, 255, 255))
bullet_image = pygame.transform.scale(bullet_image, (20, 20))

bullets2_image = pygame.image.load("mashedpotatoes.jpg").convert()
bullets2_image.set_colorkey((255, 255, 255))
bullets2_image = pygame.transform.scale(bullets2_image, (20, 20))

# =========================
# Game Variables
# =========================
x1, y1 = 0, 0
x2, y2 = 750, 550
speed = 5

bullets1 = []   # Player 1 bullets
bullets2 = []   # Player 2 bullets
bullet_speed = 5

last_shot_time1 = 0
last_shot_time2 = 0
shoot_delay = 500

potato_health = 10
mashed_potato_health = 10

clock = pygame.time.Clock()

# =========================
# Main Game Loop
# =========================
running = True
while running:
    clock.tick(60)
    current_time = pygame.time.get_ticks()
    keys = pygame.key.get_pressed()

    # --- Events ---
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                pygame.quit()
                sys.exit()

    # =========================
    # Movement
    # =========================
    # Player 1
    if keys[pygame.K_w] and y1 > 0:
        y1 -= speed
    if keys[pygame.K_s] and y1 < SCREEN_HEIGHT - new_size[1]:
        y1 += speed
    if keys[pygame.K_a] and x1 > 0:
        x1 -= speed
    if keys[pygame.K_d] and x1 < SCREEN_WIDTH - new_size[0]:
        x1 += speed

    # Player 2
    if keys[pygame.K_UP] and y2 > 0:
        y2 -= speed
    if keys[pygame.K_DOWN] and y2 < SCREEN_HEIGHT - new_size[1]:
        y2 += speed
    if keys[pygame.K_LEFT] and x2 > 0:
        x2 -= speed
    if keys[pygame.K_RIGHT] and x2 < SCREEN_WIDTH - new_size[0]:
        x2 += speed

    # Player collision pushback
    if potato_img.get_rect(topleft=(x1, y1)).colliderect(
        mashed_potato_img.get_rect(topleft=(x2, y2))
    ):
        x2 -= speed
        y2 -= speed

    # =========================
    # Shooting
    # =========================
    if keys[pygame.K_LSHIFT] and current_time - last_shot_time1 > shoot_delay:
        bullets1.append([x1 + new_size[0], y1 + new_size[1] // 2])
        last_shot_time1 = current_time

    if keys[pygame.K_RSHIFT] and current_time - last_shot_time2 > shoot_delay:
        bullets2.append([x2 - 20, y2 + new_size[1] // 2])
        last_shot_time2 = current_time

    # =========================
    # Update Bullets
    # =========================
    # Player 1 bullets
    for b in bullets1[:]:
        b[0] += bullet_speed

        if b[0] > SCREEN_WIDTH:
            bullets1.remove(b)
            continue

        if mashed_potato_img.get_rect(topleft=(x2, y2)).colliderect(
            pygame.Rect(b[0], b[1], 20, 20)
        ):
            mashed_potato_health -= 1
            bullets1.remove(b)
            print("Player 1 hit Player 2!")
            continue

    # Player 2 bullets
    for b in bullets2[:]:
        b[0] -= bullet_speed

        if b[0] < 0:
            bullets2.remove(b)
            continue

        if potato_img.get_rect(topleft=(x1, y1)).colliderect(
            pygame.Rect(b[0], b[1], 20, 20)
        ):
            potato_health -= 1
            bullets2.remove(b)
            print("Player 2 hit Player 1!")
            continue

    # =========================
    # Drawing
    # =========================
    screen.blit(background_image, (0, 0))
    screen.blit(potato_img, (x1, y1))
    screen.blit(mashed_potato_img, (x2, y2))

    for b in bullets1:
        screen.blit(bullet_image, (b[0], b[1]))

    for b in bullets2:
        screen.blit(bullets2_image, (b[0], b[1]))

    pygame.display.flip()

pygame.quit()
