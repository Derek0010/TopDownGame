import pygame
from constants import *
from rooms import *
from timer import Timer

class Level:
    def __init__(self):
        self.tile_types = ["grey", "orange", "blue"]
        self.color = self.tile_types[1]
        self.collide_tiles = [] # A list of all tiles that can be collided with
        self.current_room = (0,0) # Current room loaded cordinates

        self.new_player_pos = pygame.Rect(0, 0, TILE_SIZE, TILE_SIZE)
        self.move_player_dist = (0,0)

        self.game_state = "running"
        self.transition_timer = Timer()

        self.get_room_collisions()

    def return_collide_tiles(self):
        return self.collide_tiles

    def check_left_right(self, player_pos):
        self.new_player_pos = player_pos
        if player_pos.x > WIDTH - TILE_SIZE:                                 # Which direction the player is trying to go
            for room in valid_rooms:                                         # Check all valid rooms
                if room == (self.current_room[0] + 1, self.current_room[1]): # If there is a valid room in that direction 
                    self.current_room = room                                 # Load it
                    self.new_player_pos.x = 0                                # Set the players new location
                    return True                                   
                else:                                                        # If there is no valid room
                    self.new_player_pos.x = WIDTH - TILE_SIZE                # Stick the player to the edge of the screen
        
        elif player_pos.x < 0:
            for room in valid_rooms:
                if room == (self.current_room[0] - 1, self.current_room[1]):
                    self.current_room = room
                    self.new_player_pos.x = WIDTH - TILE_SIZE
                    return True
                else:
                    self.new_player_pos.x = 0

    def check_up_down(self, player_pos):
        if player_pos.y > HEIGHT - TILE_SIZE:
            for room in valid_rooms:
                if room == (self.current_room[0], self.current_room[1] + 1):
                    self.current_room = room
                    self.new_player_pos.y = 0
                    return True
                else:
                    self.new_player_pos.y = HEIGHT - TILE_SIZE

        elif player_pos.y < 0:
            for room in valid_rooms:
                if room == (self.current_room[0], self.current_room[1] - 1):
                    self.current_room = room
                    self.new_player_pos.y = HEIGHT - TILE_SIZE
                    return True
                else:
                    self.new_player_pos.y = 0

    def get_room_collisions(self):
        self.collide_tiles.clear()
        for y, row in enumerate(valid_rooms[self.current_room]):
            for x, tile in enumerate(row):
                if tile == " ":
                    continue
                rect = pygame.Rect((x*TILE_SIZE, y*TILE_SIZE, TILE_SIZE, TILE_SIZE))
                self.collide_tiles.append((rect))

    def check_for_update(self, player_pos):
        if self.check_left_right(player_pos) or self.check_up_down(player_pos):
            self.game_state = "level transition"
            self.collide_tiles.clear()

        if self.game_state == "level transition":
            self.transition_timer.update()

            if not self.transition_timer.is_running():
                self.transition_timer.set_timer(SCREEN_TRANSITION_TIME)

            if self.transition_timer.is_up():
                self.game_state = "running"
                self.update() # Loads collision after player has been moved

        return self.game_state

    def update(self):
        self.get_room_collisions()

    def draw(self, screen):
        for tile in self.collide_tiles:
            pygame.draw.rect(screen, self.color, tile, 1)