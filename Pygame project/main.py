import pygame
from constants import *
from player import Player
from level import Level

pygame.init()

window = pygame.display.set_mode((WIDTH * SCALE, TOTAL_HEIGHT * SCALE)) # What the user sees
pygame.display.set_caption("Top Down Game")

screen = pygame.Surface((WIDTH, TOTAL_HEIGHT)) # The game surface before it is scaled

clock = pygame.time.Clock()

game_state = "running"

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
    if game_state == "running":
        player.update(*level.return_collide_entities()) # checks player collision with level objects and updates player position and action

    game_state = level.check_for_update(player.return_position()) # Changes player position if a new room is loaded and returns new game state to freeze things
    

    # --- Draw Game ---
    screen.fill((20, 20, 30))

    level.draw(screen)
    player.draw(screen)

    # --- Scale ---
    screen_scaled = pygame.transform.scale_by(screen, SCALE)
    window.blit(screen_scaled, (0, HUD_HEIGHT * SCALE))
    
    player.draw_hud(window)

    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()