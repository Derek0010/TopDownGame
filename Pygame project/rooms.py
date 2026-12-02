import pygame
from constants import *

room_0_0 = [
    "                ",
    "       B        ",
    "                ",
    "                ",
    "                ",
    "                ",
    "         P      ",
    "                ",
    "     OOOO       ",
    "                ",
    "                "
]


class Level:
    def __init__(self):
        self.tile_types = ["grey", "orange", "blue"]
        self.color = self.tile_types[0]

    def draw(self, screen):
        for y, row in enumerate(room_0_0):
            for x, tile in enumerate(row):
                if tile == " ":
                    self.color = self.tile_types[0]
                elif tile == "O":
                    self.color = self.tile_types[1]
                elif tile == "B":
                    self.color = self.tile_types[2]

                pygame.draw.rect(screen, self.color, (x*TILE_SIZE, y*TILE_SIZE, TILE_SIZE, TILE_SIZE), 1)