import pygame
from constants import *
from rooms import *

class Level:
    def __init__(self):
        self.tile_types = ["grey", "orange", "blue"]
        self.color = self.tile_types[0]
        self.collide_tiles = [] # a list of all tiles that can be collided with
        self.current_room = (0,0)
        self.new_player_pos = (0,0)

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
                    self.get_room_collisions()                               
                    break                                     
                else:                                                        # If there is no valid room
                    self.new_player_pos.x = WIDTH - TILE_SIZE                     # Stick the player to the edge of the screen
        
        elif player_pos.x < 0:
            for room in valid_rooms:
                if room == (self.current_room[0] - 1, self.current_room[1]):
                    self.current_room = room
                    self.new_player_pos.x = WIDTH - TILE_SIZE
                    self.get_room_collisions()
                    break
                else:
                    self.new_player_pos.x = 0

    def check_up_down(self, player_pos):
        if player_pos.y > HEIGHT - TILE_SIZE:
            for room in valid_rooms:
                if room == (self.current_room[0], self.current_room[1] + 1):
                    self.current_room = room
                    self.new_player_pos.y = 0
                    self.get_room_collisions()
                    break
                else:
                    self.new_player_pos.y = HEIGHT - TILE_SIZE

        elif player_pos.y < 0:
            for room in valid_rooms:
                if room == (self.current_room[0], self.current_room[1] - 1):
                    self.current_room = room
                    self.new_player_pos.y = HEIGHT - TILE_SIZE
                    self.get_room_collisions()
                    break
                else:
                    self.new_player_pos.y = 0

    def update(self, player_pos): # Returns the players new position or passes if they are not on the edge of the screen
        self.new_player_pos = player_pos
        self.check_left_right(player_pos) # Checks and can load the left and right sides of the room
        self.check_up_down(player_pos) # Checks and can load the top and bottom of a room

        return self.new_player_pos # Returns player position, can be unchanged

    def get_room_collisions(self):
        self.collide_tiles.clear()
        for y, row in enumerate(valid_rooms[self.current_room]):
            for x, tile in enumerate(row):
                if tile == " ":
                    continue
                elif tile == "O":
                    self.color = self.tile_types[1]
                elif tile == "B":
                    self.color = self.tile_types[2]
                rect = pygame.Rect((x*TILE_SIZE, y*TILE_SIZE, TILE_SIZE, TILE_SIZE))
                self.collide_tiles.append((rect))


    def draw(self, screen):
        for tile in self.collide_tiles:
            pygame.draw.rect(screen, self.color, tile, 1)