import pygame
import random

# Initialize pygame
pygame.init()

# Screen setup
WIDTH, HEIGHT = 600, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Changing Rectangles")

clock = pygame.time.Clock()

# Rectangle positions
rect1 = pygame.Rect(150, 150, 100, 100)
rect2 = pygame.Rect(350, 150, 100, 100)

running = True
while running:
    clock.tick(60)  # 60 FPS

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Generate random colors
    color1 = (random.randint(0,255), random.randint(0,255), random.randint(0,255))
    color2 = (random.randint(0,255), random.randint(0,255), random.randint(0,255))

    # Fill background
    screen.fill((0, 0, 0))

    # Draw rectangles
    pygame.draw.rect(screen, color1, rect1)
    pygame.draw.rect(screen, color2, rect2)

    # Update display
    pygame.display.flip()

pygame.quit()