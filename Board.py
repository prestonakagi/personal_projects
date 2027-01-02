"""
Board Class for con_game_local.py
"""
import pygame

class Board():
    def __init__(self, color1: str, color2: str, row_global: int, column_global: int, board_rows=6, board_columns=3, capital_row=2, capital_column=2):
        self.color1 = color1
        self.color2 = color2
        self.row_global = row_global # position on the global grid
        self.column_global = column_global
        self.board_rows = board_rows
        self.board_columns = board_columns
        self.capital_row = capital_row
        self.capital_column = capital_column

    def generate_token(self, bag_of_tokens):
        # bag_of_tokens: list of Token instances
        pass

    def get_global_cells(self):
        """Returns a set of (global_col, global_row) tuples this board occupies."""
        cells = set()
        for r in range(self.board_rows):
            for c in range(self.board_columns):
                cells.add((self.column_global + c, self.row_global + r))
        return cells

    def draw_board(self, surface, grid_rows: int, grid_cols: int, number_of_tiles_shift_row: int, number_of_tiles_shift_column: int, tile_size: int):
        # row = 0 column = 0 is top left corner of window.
        for row in range(grid_rows):
            for col in range(grid_cols):
                # color = (220, 220, 220) if (row + col) % 2 == 0 else (160, 160, 160)
                color = self.color1 if (row + col) % 2 == 0 else self.color2
                rect = pygame.Rect(col * tile_size + (tile_size * number_of_tiles_shift_column), row * tile_size + (tile_size * number_of_tiles_shift_row), tile_size, tile_size)
                pygame.draw.rect(surface, color, rect)
        
        '''for g_col, g_row in self.get_global_cells():
            rect = pygame.Rect(
                g_col * tile_size, g_row * tile_size, tile_size, tile_size
            )
            # Checkerboard shading per board
            # shade = 20 if (g_col + g_row) % 2 == 0 else -20
            # tile_color = tuple(max(0, min(255, c + shade)) for c in self.color)
            color = self.color1 if (g_row + g_col) % 2 == 0 else self.color2
            pygame.draw.rect(surface, color, rect)
            pygame.draw.rect(surface, (40, 40, 40), rect, 1)'''


    # translate or slide board
    def slide(self, d_col: int, d_row: int, global_cols: int, global_rows: int, other_board):
        """Translates the board on the global grid if 
        it stays in bounds and doesn't overlap other board.
        
        global_cols and global_rows are respective constants for global grid of screen.
        """
        new_col = self.column_global + d_col
        new_row = self.row_global + d_row

        # 1. Global boundary check
        if not (0 <= new_col and new_col + self.cols <= global_cols):
            return
        if not (0 <= new_row and new_row + self.rows <= global_rows):
            return

        # 2. Overlap check against the other board
        candidate_cells = {
            (new_col + c, new_row + r)
            for r in range(self.rows)
            for c in range(self.cols)
        }
        if candidate_cells.isdisjoint(other_board.get_global_cells()):
            self.column_global = new_col
            self.row_global = new_row


    def rotate(self):
        pass

    # move other board(s) so at least 1 square of this board lines up.
    def align_boards(self):
        pass