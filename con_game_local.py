"""
Board game learned at Dragonsteel Nexus convention 2026.
This python file (game) made for personal, not commercial use.

Set up: for 2 players
Global (grid) 12 x 12 squares plus #TODO ___ for turn menu buttons.
Local Two boards 6 rows x 3 columns with spawn space at (2, 2).
(Bag) 6 each of (circle) tokens (Investiture) 1, 2, 3, and aluminum. Each player own color of tokens.

End of game:
Opposite player numbered token in your spawn square.
"""

import pygame

from Board import Board
from Tokens import NumberedToken, AluminumToken

# Classes need:
# Board
    # methods to translate board, rotate board, and (then) align boards. 
# Token (Parent)
    # NumberedToken (child)
        # move_token method, which includes conditional for combat
    # AluminumToken (child)

# planning for up to 4 players in future
player_numbers = [1, 2]
colors_board = [["green", "blue"], ["dark green", "dark blue"]]
TILE_SIZE = 64
GLOBAL_ROWS, GLOBAL_COLS = 12, 15
GLOBAL_WIDTH, GLOBAL_HEIGHT = GLOBAL_COLS * TILE_SIZE, GLOBAL_ROWS * TILE_SIZE
GRID_ROWS, GRID_COLS = 3, 6 # Board grid
# Board width and height
WIDTH, HEIGHT = GRID_COLS * TILE_SIZE, GRID_ROWS * TILE_SIZE

rows_global = [2 * TILE_SIZE + (TILE_SIZE * 7), 0]
columns_global = [2 * TILE_SIZE + (TILE_SIZE * 7), 0]
board_1, board_2 = Board(colors_board[0][0], colors_board[1][0], rows_global[0], columns_global[0]), Board(colors_board[0][1], colors_board[1][1], rows_global[0], columns_global[0])
boards = [board_1, board_2]

colors_tokens = ["light green", "light blue"]

def make_bag_of_tokens(player_number: int, number_each_type: int, ):
    bag_of_tokens = []
    for i in range(1, 4): # token numbers 1, 2, 3
        for j in range(1, number_each_type + 1):
            numbered_token = NumberedToken(colors_tokens[player_number - 1], f"Token{i}_{j}", [2, 2], i)
            bag_of_tokens.append(numbered_token)

    for k in range(1, number_each_type + 1):
        aluminum_token = AluminumToken(colors_tokens[player_number - 1], f"Al_{k}", [0, 0])
        bag_of_tokens.append(aluminum_token)

    return bag_of_tokens

bag_of_tokens_1 = make_bag_of_tokens(1, 6)
bag_of_tokens_2 = make_bag_of_tokens(2, 6)
bags = [bag_of_tokens_1, bag_of_tokens_2]
# print(f"{len(bag_of_tokens_1)=}\n{len(bag_of_tokens_2)=}")
# for token1, token2 in zip(bag_of_tokens_1, bag_of_tokens_2):
#     print(f"{token1.name} {token1.color}   {token2.name} {token2.color}") # correct 31DEC26

# Global variables:
# players = list of dictionaries, one dict each player 
    # {"name": "Player 1", 
    # "color": ___, 
    # "board_1": Board instance,
    # "bag_of_tokens": list of Token instances,
    # "times_can_move_board": 2, 
    # "visited_squares_this_turn": list of [x, y]'s}
        # end of turn, reset "visited_squares_this_turn" outer list to [].

players = []
for num, color1, color2, board, bag in zip(player_numbers, colors_board[0], colors_board[1], boards, bags):
    player_dict = {
    "name": f"Player {num}", 
    "color1": color1,
    "color2": color2, 
    "board": board,
    "bag_of_tokens": bag,
    "times_can_move_board": 2, 
    "visited_squares_this_turn": []
    }
    players.append(player_dict)

# print(f"{players=}") # correct 31DEC26

# Store positions as (col, row) grid coordinates. other tokens are ones on boards.
# active_token = [2, 2]
# other_tokens = {(4, 2), (2, 5), (5, 5)}  # Use a set for fast collision lookups

# moves_allowed_this_turn = 3
# moves_remaining = moves_allowed_this_turn

def draw_global_grid(surface):
    for x in range(0, GLOBAL_WIDTH, TILE_SIZE):
        pygame.draw.line(surface, (0, 0, 0), (x, 0), (x, GLOBAL_HEIGHT))
    for y in range(0, GLOBAL_HEIGHT, TILE_SIZE):
        pygame.draw.line(surface, (0, 0, 0), (0, y), (GLOBAL_WIDTH, y))


# --- Configuration ---
# Global grid at least 12 x 12 squares
# Local Two boards 3 x 6 with spawn space at (2, 2).
'''GRID_ROWS, GRID_COLS = 8, 8
TILE_SIZE = 64
WIDTH, HEIGHT = GRID_COLS * TILE_SIZE, GRID_ROWS * TILE_SIZE'''



pygame.init()
screen = pygame.display.set_mode((GLOBAL_WIDTH, GLOBAL_HEIGHT))
clock = pygame.time.Clock()



# --- Main Loop ---
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # listening for events like:
        # KEYDOWN fires once per physical press (prevents continuous sliding)
        # elif event.type == pygame.KEYDOWN:
        # or mouse click on menu button
        # example ____

        # Each turn do one of following:
            # Generate one random token from bag.
            # Move one token.
            # Can only do twice a game, transform and/or rotate own board (and resolve all boards).

    # Game end when one of current player's numbered tokens is in other player's board's spawning square (capital).
    
    # --- Drawing ---
    # screen.fill((30, 30, 30)) # rgb for black
    screen.fill((255, 255, 255)) # rgb for white

    # Draw global grid
    # draw_global_grid(screen) # to see grid (for testing)

    # Draw Board 1
    '''
    for row in range(GRID_ROWS):
        for col in range(GRID_COLS):
            # color = (220, 220, 220) if (row + col) % 2 == 0 else (160, 160, 160)
            color = board_1.color1 if (row + col) % 2 == 0 else board_1.color2
            rect = pygame.Rect(col * TILE_SIZE, row * TILE_SIZE, TILE_SIZE, TILE_SIZE)
            pygame.draw.rect(screen, color, rect)
    '''
    board_1.draw_board(screen, GRID_ROWS, GRID_COLS, 0, 0, TILE_SIZE)
    board_2.draw_board(screen, GRID_ROWS, GRID_COLS, 3, 7, TILE_SIZE)

    # Draw Board 2
    '''for row in range(GRID_ROWS):
        for col in range(GRID_COLS):
            # color = (220, 220, 220) if (row + col) % 2 == 0 else (160, 160, 160)
            color = board_2.color1 if (row + col) % 2 == 0 else board_2.color2
            rect = pygame.Rect(col * TILE_SIZE + (TILE_SIZE * 7), row * TILE_SIZE, TILE_SIZE, TILE_SIZE) # the addition shifts position of whole board
            pygame.draw.rect(screen, color, rect)'''

    pygame.display.flip()
    clock.tick(60)


pygame.quit()