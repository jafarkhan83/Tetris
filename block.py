from colors import Colors
import pygame
from position import Position

class Block:
    def __init__(self, id):
        self.id = id
        self.cells = {}
        self.cell_size = 30
        self.rotation_state = 0
        self.colors = Colors.get_cell_colors()
        self.row_offset = 0
        self.column_offset = 0

    def move(self, row_offset, column_offset):
        self.row_offset += row_offset
        self.column_offset += column_offset
        
    def get_cell_position(self):
        tiles = self.cells[self.rotation_state]
        moved_tiles = []
        for tile in tiles:
            moved_tile = Position(tile.row +self.row_offset, tile.column +self.column_offset)
            moved_tiles.append(moved_tile)
        return moved_tiles

    def draw(self, screen, offset_x, offset_y):
        tiles = self.get_cell_position()
        for tile in tiles:
            tile_rect = pygame.Rect(
                tile.column * self.cell_size + offset_x,
                tile.row * self.cell_size + offset_y,
                self.cell_size - 1,
                self.cell_size - 1
            )
            pygame.draw.rect(screen, self.colors[self.id], tile_rect)

    def rotate(self):
        self.rotation_state += 1
        if self.rotation_state == len(self.cells): self.rotation_state = 0

    def undo_rotate(self):
        self.rotation_state -= 1
        if self.rotation_state < 0: self.rotation_state = len(self.cells)-1
