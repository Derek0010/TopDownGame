import pygame
from constants import *
from timer import Timer

class Player:
    def __init__(self):
        self.surface = pygame.Surface((TILE_SIZE,TILE_SIZE))
        self.surface.fill("white")
        self.rect = self.surface.get_rect(topleft = (100,100))

        self.speed = PLAYER_SPEED
        self.direction = "north"
        self.can_move = True

        self.attack_length = Timer()
        self.attack_cooldown = Timer()
        self.sword_rect = None

    def move_vertical(self):
        if self.can_move:
            if self.keys[pygame.K_UP]:
                self.rect.y -= self.speed
                self.direction = "north"
            if self.keys[pygame.K_DOWN]:
                self.rect.y += self.speed
                self.direction = "south"

    def move_horizontal(self):
        if self.can_move:
            if self.keys[pygame.K_LEFT]:
                self.rect.x -= self.speed
                self.direction = "west"
            if self.keys[pygame.K_RIGHT]:
                self.rect.x += self.speed
                self.direction = "east"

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
        
    def attack(self):
        if self.direction == "north":
            self.sword_rect = pygame.Rect(self.rect.x + TILE_SIZE / 3, self.rect.y - TILE_SIZE, TILE_SIZE / 2, TILE_SIZE)
        elif self.direction == "south":
            self.sword_rect = pygame.Rect(self.rect.x + TILE_SIZE / 3, self.rect.y + TILE_SIZE, TILE_SIZE / 2, TILE_SIZE)
        elif self.direction == "west":
            self.sword_rect = pygame.Rect(self.rect.x - TILE_SIZE, self.rect.y + TILE_SIZE / 3, TILE_SIZE, TILE_SIZE / 2)
        elif self.direction == "east":
            self.sword_rect = pygame.Rect(self.rect.x + TILE_SIZE, self.rect.y + TILE_SIZE / 3, TILE_SIZE, TILE_SIZE / 2)


    def update_attack(self):
        self.attack_cooldown.update()
        self.attack_length.update()

        if self.keys[pygame.K_SPACE]:
            if self.attack_cooldown.is_up():
                self.attack_length.set_timer(ATTACK_TIME_LENGTH)
                self.attack_cooldown.set_timer(ATTACK_COOLDOWN)
                self.attack()

        if self.attack_length.is_up():
            self.sword_rect = None
            self.can_move = True
        else:
            self.can_move = False


    def update(self, tiles):
        self.keys = pygame.key.get_pressed()

        self.update_attack()
 
        self.move_vertical()
        self.check_collision_vertical(tiles)
 
        self.move_horizontal()
        self.check_collision_horizontal(tiles)

    def draw(self, screen):
        screen.blit(self.surface, self.rect)
        if self.sword_rect:
            pygame.draw.rect(screen, "red", (self.sword_rect), 1)

        