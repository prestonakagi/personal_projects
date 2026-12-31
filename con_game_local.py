"""
Board game learned at Dragonsteel Nexus convention 2026.
This python file (game) made for personal, not commercial use.

Set up: for 2 players
Global (grid) 12 x 12 squares plus #TODO ___ for turn menu buttons.
Local Two boards 3 x 6 with spawn space at (2, 2).
(Bag) 6 each of (circle) tokens (Investiture) 1, 2, 3, and aluminum. Each player own color of tokens.

End of game:
Opposite player numbered token in your spawn square.
"""

import pygame

# --- Configuration ---
GRID_ROWS, GRID_COLS = 8, 8
TILE_SIZE = 64
WIDTH, HEIGHT = GRID_COLS * TILE_SIZE, GRID_ROWS * TILE_SIZE

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()

# --- Configuration ---
GRID_ROWS, GRID_COLS = 8, 8
TILE_SIZE = 64
WIDTH, HEIGHT = GRID_COLS * TILE_SIZE, GRID_ROWS * TILE_SIZE

# --- Main Loop ---
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False


    # pygame.display.flip()
    # clock.tick(60)


pygame.quit()