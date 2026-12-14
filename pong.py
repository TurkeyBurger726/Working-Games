import pygame
import sys

# Initialize Pygame
pygame.init()

# Constants
WIDTH, HEIGHT = 800, 600
BALL_SPEED_X, BALL_SPEED_Y = 10,10
PADDLE_SPEED = 15

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

# Screen setup
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Pong")

clock = pygame.time.Clock()

# Paddle dimensions
paddle_width, paddle_height = 15, 90

# Player 1 (Left)
player_x, player_y = 30, HEIGHT // 2 - paddle_height // 2
player_score = 0

# Opponent / AI (Right)
opponent_x, opponent_y = WIDTH - 45, HEIGHT // 2 - paddle_height // 2
opponent_score = 0

# Ball
ball_x, ball_y = WIDTH // 2, HEIGHT // 2
ball_dx, ball_dy = BALL_SPEED_X, BALL_SPEED_Y

font = pygame.font.Font(None, 74)

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    # Movement - Player 1 (W and S keys)
    keys = pygame.key.get_pressed()
    if keys[pygame.K_w] and player_y > 0:
        player_y -= PADDLE_SPEED
    if keys[pygame.K_s] and player_y < HEIGHT - paddle_height:
        player_y += PADDLE_SPEED

    # Movement - Opponent AI (tracks the ball)
    if opponent_y + paddle_height // 2 < ball_y and opponent_y < HEIGHT - paddle_height:
        opponent_y += PADDLE_SPEED - 2
    if opponent_y + paddle_height // 2 > ball_y and opponent_y > 0:
        opponent_y -= PADDLE_SPEED - 2

    # Ball movement
    ball_x += ball_dx
    ball_y += ball_dy
    # Ball collision with top/bottom walls
    if ball_y <= 0 or ball_y >= HEIGHT - 15:
        ball_dy *= -1

    # Paddle and ball rectangles for collision detection
    player_rect = pygame.Rect(player_x, player_y, paddle_width, paddle_height)
    opponent_rect = pygame.Rect(opponent_x, opponent_y, paddle_width, paddle_height)
    ball_rect = pygame.Rect(ball_x, ball_y, 15, 15)

    # Ball collision with paddles
    if ball_rect.colliderect(player_rect) or ball_rect.colliderect(opponent_rect):
        ball_dx *= -1

    # Scoring
    if ball_x <= 0:
        opponent_score += 1
        ball_x, ball_y = WIDTH // 2, HEIGHT // 2
        ball_dx *= -1
    elif ball_x >= WIDTH:
        player_score += 1
        ball_x, ball_y = WIDTH // 2, HEIGHT // 2
        ball_dx *= -1

    # Drawing graphics
    screen.fill(BLACK)
    pygame.draw.rect(screen, WHITE, player_rect)
    pygame.draw.rect(screen, WHITE, opponent_rect)
    pygame.draw.ellipse(screen, WHITE, ball_rect)
    pygame.draw.aaline(screen, WHITE, (WIDTH // 2, 0), (WIDTH // 2, HEIGHT))

    # Render scores
    player_text = font.render(str(player_score), True, WHITE)
    screen.blit(player_text, (WIDTH // 4, 20))
    opponent_text = font.render(str(opponent_score), True, WHITE)
    screen.blit(opponent_text, (WIDTH * 3 // 4 - 20, 20))

    pygame.display.update()
    clock.tick(60)