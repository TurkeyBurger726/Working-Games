import pygame
import sys

pygame.init()

# Window
WIDTH, HEIGHT = 600, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Simple Pygame GUI")

# Colors
BG = (30, 30, 40)
WHITE = (255, 255, 255)
BUTTON = (70, 130, 200)
BUTTON_HOVER = (90, 160, 230)
INPUT_BG = (50, 50, 60)

# Fonts
font = pygame.font.Font(None, 32)
big_font = pygame.font.Font(None, 48)

# Button
button_rect = pygame.Rect(200, 250, 200, 50)

# Text input
input_rect = pygame.Rect(150, 150, 300, 45)
text = ""
active = False

clock = pygame.time.Clock()

while True:
    mouse_pos = pygame.mouse.get_pos()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        # Mouse click
        if event.type == pygame.MOUSEBUTTONDOWN:
            if input_rect.collidepoint(event.pos):
                active = True
            else:
                active = False

            if button_rect.collidepoint(event.pos):
                print("Button clicked!")

        # Keyboard input
        if event.type == pygame.KEYDOWN and active:
            if event.key == pygame.K_BACKSPACE:
                text = text[:-1]
            elif event.key == pygame.K_RETURN:
                print("You entered:", text)
            else:
                text += event.unicode

    # Draw background
    screen.fill(BG)

    # Title
    title = big_font.render("My Pygame GUI", True, WHITE)
    screen.blit(title, title.get_rect(center=(WIDTH // 2, 70)))

    # Text input
    pygame.draw.rect(screen, INPUT_BG, input_rect, border_radius=8)
    pygame.draw.rect(screen, WHITE, input_rect, 2, border_radius=8)

    input_text = font.render(text, True, WHITE)
    screen.blit(input_text, (input_rect.x + 10, input_rect.y + 8))

    # Button
    button_color = BUTTON_HOVER if button_rect.collidepoint(mouse_pos) else BUTTON
    pygame.draw.rect(screen, button_color, button_rect, border_radius=8) # Draw button with rounded corners

    button_text = font.render("Click Me", True, WHITE)
    screen.blit(button_text, button_text.get_rect(center=button_rect.center))

    pygame.display.flip()
    clock.tick(60)


    