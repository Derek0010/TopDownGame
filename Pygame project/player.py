import pygame
from constants import *
from timer import Timer

class Player:
    def __init__(self):
        self.load_images()

        self.direction = "north"
        self.rect = self.player_sprites["Player idle"][self.direction].get_rect(topleft = (100,100))
        self.pos = pygame.Vector2(100,100)

        self.max_health = PLAYER_HEALTH
        self.health = self.max_health

        self.speed = PLAYER_SPEED
        self.can_move = True

        self.knockback_timer = Timer()
        self.knockback = pygame.Vector2(0,0)

        self.attack_length = Timer()
        self.attack_cooldown = Timer()
        self.sword_rect = None

    def load_images(self):
        self.health_image = pygame.image.load("Pygame project/Assets/HUD/Health Full.png").convert_alpha()
        self.health_image = pygame.transform.scale(self.health_image, (TILE_SIZE*SCALE, TILE_SIZE*SCALE))
        self.empty_health_image = pygame.image.load("Pygame project/Assets/HUD/Health Empty.png").convert_alpha()
        self.empty_health_image = pygame.transform.scale(self.empty_health_image, (TILE_SIZE*SCALE, TILE_SIZE*SCALE))

        self.player_sprites = {"Player idle": {}, "Sword": {}}
        # Idle player sprites
        for direction in ("north", "south", "east", "west"):
            path = "Pygame project/Assets/Player/Idle/" + direction + ".png"
            self.player_sprites["Player idle"][direction] = pygame.image.load(path).convert_alpha()

        # Sword
        for direction in ("north", "south", "east", "west"):
            path = "Pygame project/Assets/Player/Sword/" + direction + ".png"
            self.player_sprites["Sword"][direction] = pygame.image.load(path).convert_alpha()



    def move_vertical(self):
        if self.can_move:
            if self.keys[pygame.K_UP]:
                self.pos.y -= self.speed
                self.direction = "north"
            if self.keys[pygame.K_DOWN]:
                self.pos.y += self.speed
                self.direction = "south"
        self.pos.y += self.knockback.y   # outside the can_move check, so knockback works while input is off
        self.rect.y = round(self.pos.y)  # copy to the rect, then the tile check runs

    def move_horizontal(self):
        if self.can_move:
            if self.keys[pygame.K_LEFT]:
                self.pos.x -= self.speed
                self.direction = "west"
            if self.keys[pygame.K_RIGHT]:
                self.pos.x += self.speed
                self.direction = "east"
        self.pos.x += self.knockback.x
        self.rect.x = round(self.pos.x)

    def check_collision_vertical(self, tiles):
        for tile in tiles:
            if self.rect.colliderect(tile):
                self.knockback = pygame.Vector2(0,0) # If hit a wall lose knockback
                if self.rect.y > tile.y:
                    self.rect.y = tile.y + TILE_SIZE
                elif self.rect.y < tile.y:
                    self.rect.y = tile.y - TILE_SIZE
        self.pos.y = self.rect.y # Set pos to the new rect position
        
    def check_collision_horizontal(self, tiles):
        for tile in tiles:
            if self.rect.colliderect(tile):
                self.knockback = pygame.Vector2(0,0)
                if self.rect.x > tile.x:
                    self.rect.x = tile.x + TILE_SIZE
                elif self.rect.x < tile.x:
                    self.rect.x = tile.x - TILE_SIZE
        self.pos.x = self.rect.x

    def check_collision_enemies(self, enemies):
        if not self.knockback_timer.is_up():
            self.knockback_timer.update()
        else:
            self.knockback = pygame.Vector2(0,0)
            for enemy in enemies:
                if self.rect.colliderect(enemy):
                    self.health -= 1
                    self.knockback_timer.set_timer(CONTROL_LOSS_DURATION)
                    self.knockback = self.get_knockback(enemy)
                    self.knockback *= KNOCKBACK_STRENGTH

    def return_position(self):
        return self.pos

    def get_knockback(self, enemy):
        vector1 = pygame.Vector2(self.rect.x, self.rect.y)
        vector2 = pygame.Vector2(enemy.rect.x, enemy.rect.y)

        direction = vector1 - vector2
        if direction == 0:
            direction = pygame.Vector2(0,1) # If the player is perfectly inside the enemy shoots them upward

        return direction.normalize()

    def check_can_move(self):
        # If player is not switnging their sword and not taking knockback or has hit a wall
        if (self.knockback_timer.is_up() or self.knockback == pygame.Vector2(0,0)) and self.attack_cooldown.is_up():
            self.can_move = True
        else:
            self.can_move = False

    def attack(self, enemies):
        if self.direction == "north":
            self.sword_rect = pygame.Rect(self.rect.x + TILE_SIZE / 4, self.rect.y - TILE_SIZE, TILE_SIZE / 2, TILE_SIZE)
        elif self.direction == "south":
            self.sword_rect = pygame.Rect(self.rect.x + TILE_SIZE / 4, self.rect.y + TILE_SIZE, TILE_SIZE / 2, TILE_SIZE)
        elif self.direction == "west":
            self.sword_rect = pygame.Rect(self.rect.x - TILE_SIZE, self.rect.y + TILE_SIZE / 4, TILE_SIZE, TILE_SIZE / 2)
        elif self.direction == "east":
            self.sword_rect = pygame.Rect(self.rect.x + TILE_SIZE, self.rect.y + TILE_SIZE / 4, TILE_SIZE, TILE_SIZE / 2)

        for enemy in enemies:
            if self.sword_rect.colliderect(enemy):
                enemies.remove(enemy)


    def update_attack(self, enemies):
        self.attack_cooldown.update()
        self.attack_length.update()

        if self.keys[pygame.K_SPACE]:
            if self.attack_cooldown.is_up() and self.can_move:
                self.attack_length.set_timer(ATTACK_TIME_LENGTH)
                self.attack_cooldown.set_timer(ATTACK_COOLDOWN)
                self.attack(enemies)

        if self.attack_length.is_up():
            self.sword_rect = None

    def update(self, tiles, enemies):
        self.keys = pygame.key.get_pressed()

        self.knockback *= FRICTION

        self.update_attack(enemies)

        self.check_collision_enemies(enemies)

        self.check_can_move()
 
        self.move_horizontal()
        self.check_collision_horizontal(tiles)

        self.move_vertical()
        self.check_collision_vertical(tiles)


    def draw_hud(self, window):
        for i in range(self.max_health):
            if i+1 <= self.health:
                window.blit(self.health_image, (TILE_SIZE + i * TILE_SIZE*SCALE, HUD_HEIGHT/4, 0,0))
            elif i+1 > self.health:
                window.blit(self.empty_health_image, (TILE_SIZE + i * TILE_SIZE*SCALE, HUD_HEIGHT/4, 0,0))
        
    def draw(self, screen):
        self.rect.x, self.rect.y = self.pos.x, self.pos.y

        sprite = self.player_sprites["Player idle"][self.direction]
        sword_sprite = self.player_sprites["Sword"][self.direction]

        screen.blit(sprite, self.rect)
        if self.sword_rect:
            screen.blit(sword_sprite, self.sword_rect)

        