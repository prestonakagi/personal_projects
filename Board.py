"""
Board Class for con_game_local.py
"""

class Board():
    def __init__(self, color1: str, color2: str, grid_rows=6, grid_columns=3, capital_row=2, capital_column=2):
        self.color1 = color1
        self.color2 = color2

        def generate_token(bag_of_tokens):
            # bag_of_tokens: list of Token instances
            pass

        # translate or slide board
        def slide():
            pass

        def rotate():
            pass

        # move other board(s) so at least 1 square of this board lines up.
        def align_boards():
            pass