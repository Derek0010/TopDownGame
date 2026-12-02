import pygame
from constants import *
from player import Player

pygame.init()

WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Basic Pygame")
clock = pygame.time.Clock()

player = Player()

running = True
while running:

    # --- Events ---
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            running = False

    # --- Update ---
    player.update()

    # --- Draw ---
    screen.fill((20, 20, 30))
    player.draw(screen)

    pygame.display.flip()

    clock.tick(FPS)

pygame.quit()