import pygame
from constants import *

class Enemy:
    def __init__(self, x, y):
        self.surface = pygame.Surface((TILE_SIZE, TILE_SIZE))
        self.rect = self.surface.get_rect(topleft = (x,y))
        self.health = 2
        self.damage = 1
        
    def draw(self, screen):
        pygame.draw.rect(screen, "yellow", self.rect, 1)

class EnemyManager:
    def __init__(self):
        self.all_enemies = []

    def clear_enemies(self):
        self.all_enemies = []

    def return_enemies(self):
        return self.all_enemies

    def build_enemies(self, enemy_list):
        self.all_enemies.clear()
        if enemy_list:
            for enemy_rect in enemy_list:
                new_enemy = Enemy(enemy_rect.x, enemy_rect.y)
                self.all_enemies.append(new_enemy)

    def draw(self, screen):
        if self.all_enemies:
            for enemy in self.all_enemies:
                enemy.draw(screen)