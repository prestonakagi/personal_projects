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

# --- Game State ---
# Store positions as (col, row) grid coordinates
active_token = [2, 2]
other_tokens = {(4, 2), (2, 5), (5, 5)}  # Use a set for fast collision lookups

moves_allowed_this_turn = 3
moves_remaining = moves_allowed_this_turn


def try_move(dx, dy):
    """Attempts to move the active token by (dx, dy) grid squares."""
    global moves_remaining

    if moves_remaining <= 0:
        return

    new_col = active_token[0] + dx
    new_row = active_token[1] + dy

    # 1. Board Boundary Check
    if not (0 <= new_col < GRID_COLS and 0 <= new_row < GRID_ROWS):
        print("Blocked: Out of bounds")
        return

    # 2. Token Collision Check
    if (new_col, new_row) in other_tokens:
        print("Blocked: Square occupied")
        return

    # 3. Apply valid move
    active_token[0] = new_col
    active_token[1] = new_row
    moves_remaining -= 1
    print(f"Moved to {active_token}. Moves left: {moves_remaining}")


# --- Main Loop ---
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # KEYDOWN fires once per physical press (prevents continuous sliding)
        elif event.type == pygame.KEYDOWN:
            # if/elif strictly prevents simultaneous diagonal inputs
            if event.key == pygame.K_UP:
                try_move(0, -1)
            elif event.key == pygame.K_DOWN:
                try_move(0, 1)
            elif event.key == pygame.K_LEFT:
                try_move(-1, 0)
            elif event.key == pygame.K_RIGHT:
                try_move(1, 0)
            elif event.key == pygame.K_SPACE:
                # Reset moves to simulate starting a new turn
                moves_remaining = moves_allowed_this_turn
                print("New turn started!")

    # --- Drawing ---
    screen.fill((30, 30, 30))

    # Draw grid
    for row in range(GRID_ROWS):
        for col in range(GRID_COLS):
            color = (220, 220, 220) if (row + col) % 2 == 0 else (160, 160, 160)
            rect = pygame.Rect(col * TILE_SIZE, row * TILE_SIZE, TILE_SIZE, TILE_SIZE)
            pygame.draw.rect(screen, color, rect)

    # Draw blocking tokens (Red)
    for col, row in other_tokens:
        center = (col * TILE_SIZE + TILE_SIZE // 2, row * TILE_SIZE + TILE_SIZE // 2)
        pygame.draw.circle(screen, (200, 50, 50), center, TILE_SIZE // 3)

    # Draw active token (Blue)
    active_center = (
        active_token[0] * TILE_SIZE + TILE_SIZE // 2,
        active_token[1] * TILE_SIZE + TILE_SIZE // 2,
    )
    pygame.draw.circle(screen, (50, 100, 220), active_center, TILE_SIZE // 3)

    pygame.display.flip()
    clock.tick(60)


pygame.quit()