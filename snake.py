
import random
import pygame

pygame.init()

# Screen & layout settings (multiples of CELL_SIZE so grid and UI align cleanly)
WIDTH = 600
HEIGHT = 460
CELL_SIZE = 20
TOP_BAR_HEIGHT = 60

# Visible playable area: strictly below TOP_BAR_HEIGHT and inside screen bounds
PLAY_LEFT = 0
PLAY_TOP = TOP_BAR_HEIGHT
PLAY_WIDTH = WIDTH
PLAY_HEIGHT = HEIGHT - TOP_BAR_HEIGHT
PLAY_RECT = pygame.Rect(PLAY_LEFT, PLAY_TOP, PLAY_WIDTH, PLAY_HEIGHT)

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake")
clock = pygame.time.Clock()

# Palette
BG_COLOR = (15, 18, 24)
GRID_COLOR = (24, 29, 38)
HUD_BG = (22, 27, 36)
BORDER_COLOR = (52, 62, 82)
PANEL_BG = (24, 30, 41)

SNAKE_HEAD = (74, 222, 128)
SNAKE_BODY = (34, 197, 94)
SNAKE_EYE = (15, 23, 42)

FOOD_RED = (248, 113, 113)
FOOD_HIGHLIGHT = (254, 202, 202)
GOLD = (250, 204, 21)
WHITE = (241, 245, 249)
MUTED = (148, 163, 184)

# Fonts
title_font = pygame.font.SysFont("Arial", 48, bold=True)
hud_font = pygame.font.SysFont("Arial", 22, bold=True)
hud_label_font = pygame.font.SysFont("Arial", 13, bold=True)
ui_font = pygame.font.SysFont("Arial", 24, bold=True)
small_font = pygame.font.SysFont("Arial", 18)


def snap_to_grid(x, y):
    """Snap a coordinate to the nearest valid grid cell inside PLAY_RECT."""
    gx = max(PLAY_RECT.left, min(PLAY_RECT.right - CELL_SIZE, (x // CELL_SIZE) * CELL_SIZE))
    gy = max(PLAY_RECT.top, min(PLAY_RECT.bottom - CELL_SIZE, (y // CELL_SIZE) * CELL_SIZE))
    return (gx, gy)


def random_food_pos(current_snake):
    """Return a random unoccupied cell strictly inside the visible PLAY_RECT."""
    occupied = set(current_snake)
    valid_cells = [
        (x, y)
        for y in range(PLAY_RECT.top, PLAY_RECT.bottom, CELL_SIZE)
        for x in range(PLAY_RECT.left, PLAY_RECT.right, CELL_SIZE)
        if (x, y) not in occupied
    ]
    if not valid_cells:
        return None
    return random.choice(valid_cells)


def create_initial_snake():
    start_x, start_y = snap_to_grid(WIDTH // 2, PLAY_RECT.top + PLAY_HEIGHT // 2)
    return [
        (start_x, start_y),
        (start_x - CELL_SIZE, start_y),
        (start_x - 2 * CELL_SIZE, start_y),
    ]


snake = create_initial_snake()
direction = (CELL_SIZE, 0)
next_direction = direction
food = random_food_pos(snake)

score = 0
best_score = 0
paused = False
game_started = False
game_over = False
victory = False


def draw_centered_text(text, font, colour, center_x, center_y):
    surface = font.render(text, True, colour)
    rect = surface.get_rect(center=(center_x, center_y))
    screen.blit(surface, rect)
    return rect


def draw_arena():
    # Fill playable area
    pygame.draw.rect(screen, BG_COLOR, PLAY_RECT)

    # Subtle grid lines inside playable area
    for x in range(PLAY_RECT.left + CELL_SIZE, PLAY_RECT.right, CELL_SIZE):
        pygame.draw.line(screen, GRID_COLOR, (x, PLAY_RECT.top), (x, PLAY_RECT.bottom), 1)
    for y in range(PLAY_RECT.top + CELL_SIZE, PLAY_RECT.bottom, CELL_SIZE):
        pygame.draw.line(screen, GRID_COLOR, (PLAY_RECT.left, y), (PLAY_RECT.right, y), 1)

    # Crisp boundary around the visible playfield
    pygame.draw.rect(screen, BORDER_COLOR, PLAY_RECT, 2)


def draw_hud():
    hud_rect = pygame.Rect(0, 0, WIDTH, TOP_BAR_HEIGHT)
    pygame.draw.rect(screen, HUD_BG, hud_rect)
    pygame.draw.line(screen, BORDER_COLOR, (0, TOP_BAR_HEIGHT - 1), (WIDTH, TOP_BAR_HEIGHT - 1), 2)

    # Score block
    draw_centered_text("SCORE", hud_label_font, MUTED, 55, 16)
    draw_centered_text(str(score), hud_font, WHITE, 55, 38)

    # Best block
    draw_centered_text("BEST", hud_label_font, MUTED, 145, 16)
    draw_centered_text(str(best_score), hud_font, GOLD, 145, 38)

    # Length block
    draw_centered_text("LENGTH", hud_label_font, MUTED, 240, 16)
    draw_centered_text(str(len(snake)), hud_font, SNAKE_HEAD, 240, 38)

    # Right status / hint
    status_text = "PAUSED" if paused else "ARROWS / WASD"
    status_colour = GOLD if paused else MUTED
    status_surf = small_font.render(status_text, True, status_colour)
    status_rect = status_surf.get_rect(midright=(WIDTH - 18, TOP_BAR_HEIGHT // 2))
    screen.blit(status_surf, status_rect)


def draw_snake():
    for idx, (x, y) in enumerate(snake):
        rect = pygame.Rect(x + 1, y + 1, CELL_SIZE - 2, CELL_SIZE - 2)
        colour = SNAKE_HEAD if idx == 0 else SNAKE_BODY
        pygame.draw.rect(screen, colour, rect, border_radius=5)

        # Draw eyes on head facing movement direction
        if idx == 0:
            cx, cy = rect.center
            dx, dy = direction
            if dx != 0:
                eye_x = cx + (4 if dx > 0 else -4)
                pygame.draw.circle(screen, SNAKE_EYE, (eye_x, cy - 4), 2)
                pygame.draw.circle(screen, SNAKE_EYE, (eye_x, cy + 4), 2)
            else:
                eye_y = cy + (4 if dy > 0 else -4)
                pygame.draw.circle(screen, SNAKE_EYE, (cx - 4, eye_y), 2)
                pygame.draw.circle(screen, SNAKE_EYE, (cx + 4, eye_y), 2)


def draw_food():
    if food is None or not PLAY_RECT.collidepoint(food[0] + CELL_SIZE // 2, food[1] + CELL_SIZE // 2):
        return
    x, y = food
    rect = pygame.Rect(x + 2, y + 2, CELL_SIZE - 4, CELL_SIZE - 4)
    pygame.draw.rect(screen, FOOD_RED, rect, border_radius=7)
    pygame.draw.circle(screen, FOOD_HIGHLIGHT, (x + 7, y + 7), 2)


def draw_overlay(heading, heading_colour, lines):
    overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
    overlay.fill((10, 13, 18, 185))
    screen.blit(overlay, (0, 0))

    card = pygame.Rect(70, 75, WIDTH - 140, HEIGHT - 150)
    pygame.draw.rect(screen, PANEL_BG, card, border_radius=12)
    pygame.draw.rect(screen, BORDER_COLOR, card, width=2, border_radius=12)

    draw_centered_text(heading, title_font, heading_colour, WIDTH // 2, card.top + 58)

    y_cursor = card.top + 125
    for text, font, colour in lines:
        draw_centered_text(text, font, colour, WIDTH // 2, y_cursor)
        y_cursor += font.get_linesize() + 14


def reset_game():
    global snake, direction, next_direction, score, food, paused, game_over, victory
    snake = create_initial_snake()
    direction = (CELL_SIZE, 0)
    next_direction = direction
    score = 0
    paused = False
    game_over = False
    victory = False
    food = random_food_pos(snake)


running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                if not game_started:
                    game_started = True
                elif game_over or victory:
                    reset_game()
                elif paused:
                    paused = False

            elif event.key in (pygame.K_p, pygame.K_ESCAPE) and game_started and not game_over and not victory:
                paused = not paused

            elif game_started and not game_over and not victory and not paused:
                if event.key in (pygame.K_UP, pygame.K_w) and direction != (0, CELL_SIZE):
                    next_direction = (0, -CELL_SIZE)
                elif event.key in (pygame.K_DOWN, pygame.K_s) and direction != (0, -CELL_SIZE):
                    next_direction = (0, CELL_SIZE)
                elif event.key in (pygame.K_LEFT, pygame.K_a) and direction != (CELL_SIZE, 0):
                    next_direction = (-CELL_SIZE, 0)
                elif event.key in (pygame.K_RIGHT, pygame.K_d) and direction != (-CELL_SIZE, 0):
                    next_direction = (CELL_SIZE, 0)

    if game_started and not game_over and not victory and not paused:
        direction = next_direction
        head_x = snake[0][0] + direction[0]
        head_y = snake[0][1] + direction[1]
        new_head = (head_x, head_y)

        # Check collision against visible playfield boundaries
        if (
            head_x < PLAY_RECT.left
            or head_x >= PLAY_RECT.right
            or head_y < PLAY_RECT.top
            or head_y >= PLAY_RECT.bottom
        ):
            game_over = True
        else:
            will_eat = food is not None and new_head == food
            body_to_check = snake if will_eat else snake[:-1]

            if new_head in body_to_check:
                game_over = True
            else:
                snake.insert(0, new_head)
                if will_eat:
                    score += 1
                    if score > best_score:
                        best_score = score
                    food = random_food_pos(snake)
                    if food is None:
                        victory = True
                else:
                    snake.pop()

    # Render frame
    draw_hud()
    draw_arena()
    draw_food()
    draw_snake()

    if not game_started:
        draw_overlay(
            "SNAKE",
            SNAKE_HEAD,
            [
                ("Press SPACE to start", ui_font, WHITE),
                ("Move with Arrow Keys or WASD", small_font, MUTED),
                ("Press P to pause", small_font, MUTED),
            ],
        )
    elif paused:
        draw_overlay(
            "PAUSED",
            GOLD,
            [
                ("Press P or SPACE to resume", ui_font, WHITE),
                (f"Current Score: {score}", small_font, MUTED),
            ],
        )
    elif victory:
        draw_overlay(
            "YOU WIN!",
            GOLD,
            [
                (f"Final Score: {score}", ui_font, WHITE),
                (f"Best Score: {best_score}", small_font, MUTED),
                ("Press SPACE to play again", small_font, SNAKE_HEAD),
            ],
        )
    elif game_over:
        draw_overlay(
            "GAME OVER",
            FOOD_RED,
            [
                (f"Score: {score}   |   Best: {best_score}", ui_font, WHITE),
                ("Press SPACE to restart", small_font, MUTED),
            ],
        )

    pygame.display.flip()
    clock.tick(10)

pygame.quit()

