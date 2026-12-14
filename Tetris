import pygame
import random

# --- Config ---
WINDOW_WIDTH = 300
WINDOW_HEIGHT = 600
BLOCK_SIZE = 30
COLUMNS = WINDOW_WIDTH // BLOCK_SIZE
ROWS = WINDOW_HEIGHT // BLOCK_SIZE
FPS = 10

# Colors
BLACK  = (0, 0, 0)
GRAY   = (50, 50, 50)
WHITE  = (200, 200, 200)
RED    = (200, 30, 30)
GREEN  = (30, 200, 30)
BLUE   = (30, 30, 200)
CYAN   = (30, 200, 200)
MAGENTA= (200, 30, 200)
YELLOW = (200, 200, 30)
ORANGE = (255, 165, 0)

# Tetromino shapes (relative coordinates)
SHAPES = {
    'I': [(0,0), (1,0), (2,0), (3,0)],
    'O': [(0,0), (1,0), (0,1), (1,1)],
    'T': [(0,0), (1,0), (2,0), (1,1)],
    'S': [(1,0), (2,0), (0,1), (1,1)],
    'Z': [(0,0), (1,0), (1,1), (2,1)],
    'J': [(0,0), (0,1), (1,1), (2,1)],
    'L': [(2,0), (0,1), (1,1), (2,1)]
}

SHAPE_COLORS = {
    'I': CYAN,
    'O': YELLOW,
    'T': MAGENTA,
    'S': GREEN,
    'Z': RED,
    'J': BLUE,
    'L': ORANGE
}

class Piece:
    def __init__(self, shape):
        self.shape = shape
        self.blocks = SHAPES[shape][:]
        self.color = SHAPE_COLORS[shape]
        # spawn near top center
        self.x = COLUMNS // 2 - 2
        self.y = 0

    def get_cells(self):
        return [(self.x + bx, self.y + by) for (bx, by) in self.blocks]

    def move(self, dx, dy):
        self.x += dx
        self.y += dy

    def rotate(self):
        # rotate 90 degrees clockwise around (0,0)
        self.blocks = [(-by, bx) for (bx, by) in self.blocks]
        # normalize to start at min x,y >= 0
        min_x = min(bx for bx, by in self.blocks)
        min_y = min(by for bx, by in self.blocks)
        self.blocks = [(bx - min_x, by - min_y) for (bx, by) in self.blocks]

def create_grid(locked_positions):
    grid = [[BLACK for _ in range(COLUMNS)] for _ in range(ROWS)]
    for (x, y), color in locked_positions.items():
        if 0 <= y < ROWS and 0 <= x < COLUMNS:
            grid[y][x] = color
    return grid

def valid_space(piece, locked_positions):
    accepted_positions = [(x, y) for y in range(ROWS) for x in range(COLUMNS)]
    for (x, y) in piece.get_cells():
        if (x, y) not in accepted_positions:
            return False
        if (x, y) in locked_positions:
            return False
    return True

def check_lost(locked_positions):
    for (x, y) in locked_positions:
        if y < 1:
            return True
    return False

def clear_rows(locked_positions):
    # returns number of cleared rows
    rows_to_clear = []
    for y in range(ROWS):
        if all((x, y) in locked_positions for x in range(COLUMNS)):
            rows_to_clear.append(y)

    if not rows_to_clear:
        return 0

    for y in rows_to_clear:
        for x in range(COLUMNS):
            locked_positions.pop((x, y), None)

    # shift rows down
    rows_to_clear.sort()
    for y in reversed(range(ROWS)):
        for x in range(COLUMNS):
            if (x, y) in locked_positions:
                shift = sum(1 for cleared_y in rows_to_clear if cleared_y > y)
                if shift > 0:
                    color = locked_positions.pop((x, y))
                    locked_positions[(x, y + shift)] = color

    return len(rows_to_clear)

def get_new_piece():
    return Piece(random.choice(list(SHAPES.keys())))

def draw_grid_lines(surface):
    for x in range(COLUMNS):
        pygame.draw.line(surface, GRAY, (x * BLOCK_SIZE, 0), (x * BLOCK_SIZE, WINDOW_HEIGHT))
    for y in range(ROWS):
        pygame.draw.line(surface, GRAY, (0, y * BLOCK_SIZE), (WINDOW_WIDTH, y * BLOCK_SIZE))

def draw_window(surface, grid, score):
    surface.fill(BLACK)
    # draw blocks
    for y in range(ROWS):
        for x in range(COLUMNS):
            color = grid[y][x]
            if color != BLACK:
                pygame.draw.rect(surface, color,
                                 (x * BLOCK_SIZE, y * BLOCK_SIZE, BLOCK_SIZE, BLOCK_SIZE))
    draw_grid_lines(surface)

    font = pygame.font.SysFont("consolas", 24)
    label = font.render(f"Score: {score}", True, WHITE)
    surface.blit(label, (10, 10))

    pygame.display.update()

def main():
    pygame.init()
    win = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
    pygame.display.set_caption("Tetris")

    clock = pygame.time.Clock()
    locked_positions = {}
    current_piece = get_new_piece()
    next_piece = get_new_piece()
    fall_time = 0
    fall_speed = 0.5
    score = 0
    running = True

    while running:
        grid = create_grid(locked_positions)
        fall_time += clock.get_rawtime()
        clock.tick(FPS)

        # piece falls automatically
        if fall_time / 1000 >= fall_speed:
            fall_time = 0
            current_piece.move(0, 1)
            if not valid_space(current_piece, locked_positions):
                current_piece.move(0, -1)
                # lock piece
                for (x, y) in current_piece.get_cells():
                    locked_positions[(x, y)] = current_piece.color
                cleared = clear_rows(locked_positions)
                score += cleared * 100
                current_piece = next_piece
                next_piece = get_new_piece()
                if not valid_space(current_piece, locked_positions):
                    running = False

        # events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT:
                    current_piece.move(-1, 0)
                    if not valid_space(current_piece, locked_positions):
                        current_piece.move(1, 0)
                elif event.key == pygame.K_RIGHT:
                    current_piece.move(1, 0)
                    if not valid_space(current_piece, locked_positions):
                        current_piece.move(-1, 0)
                elif event.key == pygame.K_DOWN:
                    current_piece.move(0, 1)
                    if not valid_space(current_piece, locked_positions):
                        current_piece.move(0, -1)
                elif event.key == pygame.K_UP:
                    old_blocks = current_piece.blocks[:]
                    current_piece.rotate()
                    if not valid_space(current_piece, locked_positions):
                        current_piece.blocks = old_blocks

        # draw current piece on grid
        for (x, y) in current_piece.get_cells():
            if 0 <= y < ROWS and 0 <= x < COLUMNS:
                grid[y][x] = current_piece.color

        draw_window(win, grid, score)

    # game over screen
    font = pygame.font.SysFont("consolas", 36)
    text = font.render("GAME OVER", True, WHITE)
    score_text = font.render(f"Score: {score}", True, WHITE)
    win.blit(text, (WINDOW_WIDTH // 2 - text.get_width() // 2,
                    WINDOW_HEIGHT // 2 - text.get_height()))
    win.blit(score_text, (WINDOW_WIDTH // 2 - score_text.get_width() // 2,
                          WINDOW_HEIGHT // 2 + 10))
    pygame.display.update()
    pygame.time.delay(3000)
    pygame.quit()

if __name__ == "__main__":
    main()