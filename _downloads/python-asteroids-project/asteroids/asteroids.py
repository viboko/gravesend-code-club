# Asteroids - a space shooting game made with pygame.
#
# Run it with:  python asteroids.py

import pygame

# ---------------------------------------------------------------------------
# Settings - try changing these!
# ---------------------------------------------------------------------------

# How big the window is, in pixels.
WIDTH = 800
HEIGHT = 600

# Colours, as amounts of (red, green, blue), from 0 to 255.
BACKGROUND_COLOUR = (0, 0, 0)
SHIP_COLOUR = (255, 255, 255)
ASTEROID_COLOUR = (170, 170, 170)
BULLET_COLOUR = (255, 220, 0)


# ---------------------------------------------------------------------------
# Functions
# ---------------------------------------------------------------------------

def draw_ship():
    # Work out where the corners of the ship go: make a vector from the
    # middle of the ship to each corner, then turn it to face the same way
    # as the ship.
    nose = ship_position + pygame.Vector2(15, 0).rotate(ship_angle)
    left_wing = ship_position + pygame.Vector2(-10, -10).rotate(ship_angle)
    back = ship_position + pygame.Vector2(-5, 0).rotate(ship_angle)
    right_wing = ship_position + pygame.Vector2(-10, 10).rotate(ship_angle)

    # Join the corners up with lines, 2 pixels thick.
    pygame.draw.polygon(screen, SHIP_COLOUR, [nose, left_wing, back, right_wing], 2)


# (You'll write more functions here.)


# ---------------------------------------------------------------------------
# Set up the game - this all happens once, before the game starts
# ---------------------------------------------------------------------------

pygame.init()

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Asteroids")

# The clock keeps the game running at the same speed on every computer.
clock = pygame.time.Clock()

# The middle of the window.
CENTRE = (WIDTH / 2, HEIGHT / 2)

# Where the ship is, and which way it's facing (in degrees):
#   0 = right, 90 = down, 180 = left, 270 = up
ship_position = pygame.Vector2(CENTRE)
ship_angle = 270


# ---------------------------------------------------------------------------
# The game loop - everything in here happens again and again, 60 times a
# second, until the game ends
# ---------------------------------------------------------------------------

running = True
while running:

    # --- 1. Check for events (things that have just happened) ---
    for event in pygame.event.get():
        # The window's close button was clicked: end the game.
        if event.type == pygame.QUIT:
            running = False
        # The Esc key was pressed: end the game.
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            running = False

    # --- 2. Update the game (move things around) ---

    # --- 3. Draw everything ---

    # Fill the window with the background colour, to rub out the last frame.
    screen.fill(BACKGROUND_COLOUR)

    # Draw the ship.
    draw_ship()

    # Show the finished picture on the screen.
    pygame.display.flip()

    # Wait until it's time for the next frame (60 frames a second).
    clock.tick(60)

pygame.quit()
