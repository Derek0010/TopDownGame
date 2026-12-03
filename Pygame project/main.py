import pygame
from constants import *
from player import Player
from level import Level

pygame.init()

window = pygame.display.set_mode((WIDTH * SCALE, TOTAL_HEIGHT * SCALE)) # What the user sees
pygame.display.set_caption("Top Down Game")

screen = pygame.Surface((WIDTH, TOTAL_HEIGHT)) # The game surface before it is scaled

clock = pygame.time.Clock()

player = Player()
level = Level()

running = True
while running:

    # --- Events ---
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            running = False

    # --- Update ---
    player.update(level.return_collide_tiles()) # checks player collision with level objects
    player.change_location(level.update(player.return_position())) # Changes player position if a new room is loaded
    

    # --- Draw ---
    screen.fill((20, 20, 30))
    level.draw(screen)
    player.draw(screen)

    # --- Scale ---
    screen_scaled = pygame.transform.scale_by(screen, SCALE)
    window.blit(screen_scaled, (0, HUD_HEIGHT * SCALE))

    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()