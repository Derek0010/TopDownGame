import pygame
from constants import *
from rooms import *
from timer import Timer
from enemies import EnemyManager

class Level:
    def __init__(self):
        self.debug_show_collisions = False

        self.tile_types = ["grey", "orange", "blue"]
        self.color = self.tile_types[1]

        self.collide_tiles = [] # A list of all tiles that can be collided with
        self.enemies_pos = [] # A list of all enemy positions on the map
        self.enemy_manager = EnemyManager()

        self.current_room = (0,0) # Current room loaded cordinates
        self.prev_room = (0,0)
        self.current_background = self.get_background(self.current_room[0], self.current_room[1])
        self.prev_background = None
        self.room_pos = pygame.Vector2(0,0) # Used to move the room when transitioning
        self.prev_room_pos = pygame.Vector2(0,0)

        self.new_player_pos = pygame.Vector2(0,0)
        self.player_dist_per_frame = [0, 0] # Stores the distance the player needs to move each frame in a direction
        self.player_dir = "none"

        self.game_state = "running"
        self.transition_timer = Timer()

        self.get_room_entities()
        if self.enemies_pos:
            self.enemy_manager.build_enemies(self.enemies_pos)

    def get_background(self, x, y):
        try:
            image = pygame.image.load("Pygame project/Assets/Background/" + str(x) + "_" + str(y) + ".png")
        except:
            image = pygame.image.load("Pygame project/Assets/Background/Backup Background.png")
        return image
            

    def return_collide_entities(self):
        return self.collide_tiles, self.enemy_manager.return_enemies()

    def check_left_right(self, player_pos):
        if player_pos.x > WIDTH - TILE_SIZE:                                 # Which direction the player is trying to go
            for room in valid_rooms:                                         # Check all valid rooms
                if room == (self.current_room[0] + 1, self.current_room[1]): # If there is a valid room in that direction 
                    self.prev_room = self.current_room
                    self.current_room = room                                 # Load it
                    self.player_dir = "east" 
                    self.new_player_pos.x = 0                                # Set the players new location             
                    return True                                   
                else:                                                        # If there is no valid room
                    player_pos.x = WIDTH - TILE_SIZE                # Stick the player to the edge of the screen
        
        elif player_pos.x < 0:
            for room in valid_rooms:
                if room == (self.current_room[0] - 1, self.current_room[1]):
                    self.prev_room = self.current_room
                    self.current_room = room
                    self.player_dir = "west"
                    self.new_player_pos.x = WIDTH - TILE_SIZE
                    return True
                else:
                    player_pos.x = 0

    def check_up_down(self, player_pos):
        if player_pos.y > HEIGHT - TILE_SIZE:
            for room in valid_rooms:
                if room == (self.current_room[0], self.current_room[1] + 1):
                    self.prev_room = self.current_room
                    self.current_room = room
                    self.player_dir = "south"
                    self.new_player_pos.y = 0
                    return True
                else:
                    player_pos.y = HEIGHT - TILE_SIZE

        elif player_pos.y < 0:
            for room in valid_rooms:
                if room == (self.current_room[0], self.current_room[1] - 1):
                    self.prev_room = self.current_room
                    self.current_room = room
                    self.player_dir = "north"
                    self.new_player_pos.y = HEIGHT - TILE_SIZE
                    return True
                else:
                    player_pos.y = 0

    def get_room_entities(self):
        self.collide_tiles.clear()
        self.enemies_pos.clear()
        for y, row in enumerate(valid_rooms[self.current_room]):
            for x, tile in enumerate(row):
                if tile == " ":
                    continue
                elif tile == "E":
                    rect = pygame.Rect((x*TILE_SIZE, y*TILE_SIZE, TILE_SIZE, TILE_SIZE))
                    self.enemies_pos.append((rect))
                elif tile == "O":
                    rect = pygame.Rect((x*TILE_SIZE, y*TILE_SIZE, TILE_SIZE, TILE_SIZE))
                    self.collide_tiles.append((rect))

    def check_for_update(self, player_pos):
        if self.game_state == "running":
            if self.check_left_right(player_pos) or self.check_up_down(player_pos):
                self.game_state = "level transition"

                self.collide_tiles.clear() # Clears enemies and tiles before starting the transition movement
                self.enemy_manager.clear_enemies()

        if self.game_state == "level transition":
            if not self.transition_timer.is_running():
                self.transition_timer.set_timer(SCREEN_TRANSITION_TIME)
                self.player_dist_per_frame[0] = (player_pos.x - self.new_player_pos.x) / SCREEN_TRANSITION_TIME
                self.player_dist_per_frame[1] = (player_pos.y - self.new_player_pos.y) / SCREEN_TRANSITION_TIME

                self.current_background = self.get_background(self.current_room[0], self.current_room[1])
                self.prev_background = self.get_background(self.prev_room[0], self.prev_room[1])

            if self.player_dir == "north" or self.player_dir == "south":
                player_pos.y -= self.player_dist_per_frame[1]

                if self.player_dir == "north":
                    self.prev_room_pos.y += HEIGHT / SCREEN_TRANSITION_TIME
                    self.room_pos.y = self.prev_room_pos.y - HEIGHT
                else:
                    self.prev_room_pos.y -= HEIGHT / SCREEN_TRANSITION_TIME
                    self.room_pos.y = self.prev_room_pos.y + HEIGHT

            elif self.player_dir == "east" or self.player_dir == "west":
                player_pos.x -= self.player_dist_per_frame[0]

                if self.player_dir == "west":
                    self.prev_room_pos.x += WIDTH / SCREEN_TRANSITION_TIME
                    self.room_pos.x = self.prev_room_pos.x - WIDTH
                else:
                    self.prev_room_pos.x -= WIDTH / SCREEN_TRANSITION_TIME
                    self.room_pos.x = self.prev_room_pos.x + WIDTH

            self.transition_timer.update()

            if self.transition_timer.is_up():
                # Resets room pos and background used for transition
                self.room_pos = pygame.Vector2(0,0)
                self.prev_room_pos = pygame.Vector2(0,0)
                self.prev_background = None

                self.game_state = "running"
                self.update() # Loads collision after player has been moved

        return self.game_state

    def update(self):
        self.get_room_entities()
        self.enemy_manager.build_enemies(self.enemies_pos)

    def draw(self, screen):
        screen.blit(self.current_background, (self.room_pos.x, self.room_pos.y, 0, 0))
        if self.prev_background:
            screen.blit(self.prev_background, (self.prev_room_pos.x, self.prev_room_pos.y, 0, 0))
            
        if self.debug_show_collisions:
            for tile in self.collide_tiles:
                pygame.draw.rect(screen, self.color, tile, 1)

        self.enemy_manager.draw(screen)