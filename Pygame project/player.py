import pygame
from constants import *

class Player:
    def __init__(self):
        self.surface = pygame.Surface((TILE_SIZE,TILE_SIZE))
        self.surface.fill("white")
        self.rect = self.surface.get_rect(topleft = (100,100))
        self.speed = PLAYER_SPEED

    def change_location(self, new_location): # Moves the player to any new location in one frame
        self.rect.x, self.rect.y = new_location[0], new_location[1]

    def move_verticle(self):
        self.keys = pygame.key.get_pressed()

        if self.keys[pygame.K_UP]:
            self.rect.y -= self.speed
        if self.keys[pygame.K_DOWN]:
            self.rect.y += self.speed

    def move_horrizontal(self):
            if self.keys[pygame.K_LEFT]:
                self.rect.x -= self.speed
            if self.keys[pygame.K_RIGHT]:
                self.rect.x += self.speed

    def check_collision_verticle(self, objects):
        for object in objects:
            if self.rect.colliderect(object):

                if self.rect.y > object.y:
                    self.rect.y = object.y + TILE_SIZE
                elif self.rect.y < object.y:
                    self.rect.y = object.y - TILE_SIZE

    def check_collision_horrizontal(self, objects):
            for object in objects:
                if self.rect.colliderect(object):
    
                    if self.rect.x > object.x:
                        self.rect.x = object.x + TILE_SIZE
                    elif self.rect.x < object.x:
                        self.rect.x = object.x - TILE_SIZE

    def return_position(self):
        return self.rect

    def update(self, objects):
       self.move_verticle()
       self.check_collision_verticle(objects)

       self.move_horrizontal()
       self.check_collision_horrizontal(objects)

    def draw(self, screen):
        screen.blit(self.surface, self.rect)

        