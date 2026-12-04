import pygame
from constants import *

class Player:
    def __init__(self):
        self.surface = pygame.Surface((TILE_SIZE,TILE_SIZE))
        self.surface.fill("white")
        self.rect = self.surface.get_rect(topleft = (100,100))
        self.speed = PLAYER_SPEED

    def move_vertical(self):
        if self.keys[pygame.K_UP]:
            self.rect.y -= self.speed
        if self.keys[pygame.K_DOWN]:
            self.rect.y += self.speed

    def move_horizontal(self):
        if self.keys[pygame.K_LEFT]:
            self.rect.x -= self.speed
        if self.keys[pygame.K_RIGHT]:
            self.rect.x += self.speed

    def check_collision_vertical(self, tiles):
        for tile in tiles:
            if self.rect.colliderect(tile):
                if self.rect.y > tile.y:
                    self.rect.y = tile.y + TILE_SIZE
                elif self.rect.y < tile.y:
                    self.rect.y = tile.y - TILE_SIZE

    def check_collision_horizontal(self, tiles):
        for tile in tiles:
            if self.rect.colliderect(tile):
                if self.rect.x > tile.x:
                    self.rect.x = tile.x + TILE_SIZE
                elif self.rect.x < tile.x:
                    self.rect.x = tile.x - TILE_SIZE

    def return_position(self):
        return self.rect

    def update(self, tiles):
        self.keys = pygame.key.get_pressed()
 
        self.move_vertical()
        self.check_collision_vertical(tiles)
 
        self.move_horizontal()
        self.check_collision_horizontal(tiles)

    def draw(self, screen):
        screen.blit(self.surface, self.rect)

        