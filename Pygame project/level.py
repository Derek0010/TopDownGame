import pygame
from constants import *
from rooms import *
from timer import Timer
from enemies import EnemyManager

class Level:
    def __init__(self):
        self.tile_types = ["grey", "orange", "blue"]
        self.color = self.tile_types[1]
        self.collide_tiles = [] # A list of all tiles that can be collided with
        self.enemies_pos = [] # A list of all enemy positions on the map
        self.enemy_manager = EnemyManager()
        self.current_room = (0,0) # Current room loaded cordinates

        self.new_player_pos = pygame.Rect(0, 0, TILE_SIZE, TILE_SIZE)
        self.player_dist_per_frame = [0, 0] # Stores the distance the player needs to move each frame in a direction
        self.player_real_pos = [0, 0] # Used to keep track of player position when moving my decimals
        self.player_dir = "none"

        self.game_state = "running"
        self.transition_timer = Timer()

        self.get_room_entities()
        if self.enemies_pos:
            self.enemy_manager.build_enemies(self.enemies_pos)

    def return_collide_entities(self):
        return self.collide_tiles, self.enemy_manager.return_enemies()

    def check_left_right(self, player_pos):
        if player_pos.x > WIDTH - TILE_SIZE:                                 # Which direction the player is trying to go
            for room in valid_rooms:                                         # Check all valid rooms
                if room == (self.current_room[0] + 1, self.current_room[1]): # If there is a valid room in that direction 
                    self.player_dir = "east" 
                    self.current_room = room                                 # Load it
                    self.new_player_pos.x = 0                                # Set the players new location
                    return True                                   
                else:                                                        # If there is no valid room
                    player_pos.x = WIDTH - TILE_SIZE                # Stick the player to the edge of the screen
        
        elif player_pos.x < 0:
            for room in valid_rooms:
                if room == (self.current_room[0] - 1, self.current_room[1]):
                    self.player_dir = "west"
                    self.current_room = room
                    self.new_player_pos.x = WIDTH - TILE_SIZE
                    return True
                else:
                    player_pos.x = 0

    def check_up_down(self, player_pos):
        if player_pos.y > HEIGHT - TILE_SIZE:
            for room in valid_rooms:
                if room == (self.current_room[0], self.current_room[1] + 1):
                    self.player_dir = "south"
                    self.current_room = room
                    self.new_player_pos.y = 0
                    return True
                else:
                    player_pos.y = HEIGHT - TILE_SIZE

        elif player_pos.y < 0:
            for room in valid_rooms:
                if room == (self.current_room[0], self.current_room[1] - 1):
                    self.player_dir = "north"
                    self.current_room = room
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
                self.collide_tiles.clear()
                self.enemy_manager.clear_enemies()

        if self.game_state == "level transition":
            if not self.transition_timer.is_running():
                self.transition_timer.set_timer(SCREEN_TRANSITION_TIME)
                self.player_dist_per_frame[0] = (player_pos.x - self.new_player_pos.x) / SCREEN_TRANSITION_TIME
                self.player_dist_per_frame[1] = (player_pos.y - self.new_player_pos.y) / SCREEN_TRANSITION_TIME
                self.player_real_pos = [player_pos.x, player_pos.y]

            if self.player_dir == "north" or self.player_dir == "south":
                self.player_real_pos[1] -= self.player_dist_per_frame[1]
                player_pos.y = self.player_real_pos[1]

            elif self.player_dir == "east" or self.player_dir == "west":
                self.player_real_pos[0] -= self.player_dist_per_frame[0]
                player_pos.x = self.player_real_pos[0]

            self.transition_timer.update()

            if self.transition_timer.is_up():
                self.game_state = "running"
                self.update() # Loads collision after player has been moved

        return self.game_state

    def update(self):
        self.get_room_entities()
        self.enemy_manager.build_enemies(self.enemies_pos)

    def draw(self, screen):
        for tile in self.collide_tiles:
            pygame.draw.rect(screen, self.color, tile, 1)
        self.enemy_manager.draw(screen)