import numpy as np
import pygame


# Pygame init
pygame.init()
screen = pygame.display.set_mode((1280, 720))
clock = pygame.time.Clock()
running = True
dt = 0

px_scale = 200


ball = {
    "colour": "red",
    "radius": 40
}

floor = {
    "x": 0,
    "y": screen.get_height() - 80,
    "width": screen.get_width(),
    "height": 80
}
floor_rect = pygame.Rect(0, screen.get_height() - 80, screen.get_width(), 80)

player_pos = pygame.Vector2(screen.get_width() / 2, screen.get_height() / 2)
velocity_vect = pygame.Vector2(0,0)


def is_on_floor ():
    if player_pos.y >= floor["y"] - ball["radius"]:
        return True
    else:
        return False



font = pygame.font.Font('freesansbold.ttf', 32)
text = font.render(f'x: {player_pos.x}\ny: {player_pos.y}\nx speed: {velocity_vect.x}\ny speed: {velocity_vect.y}', True, "white")

textRect = text.get_rect()


# Main loop
while running:
    # poll for events
    # pygame.QUIT event means the user clicked X to close your window
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            quit()
    
    # Fill the screen with dark grey colour to wipe away anything from last frame
    screen.fill((18,19,20))



    # Draw floor
    pygame.draw.rect(screen, "white", floor_rect)

    # Draw ball
    pygame.draw.circle(screen, ball["colour"], player_pos, 40)


    # Apply gravity to ball
    velocity_vect = pygame.Vector2(velocity_vect.x, velocity_vect.y - (dt * 9.81 * px_scale))

    # Check floor collision
    if is_on_floor():
        player_pos.y = floor["y"] - ball["radius"]
        velocity_vect.y = 0
        ball["colour"] = "purple"
    else:
        ball["colour"] = "red"

    # Parse key presses
    keys = pygame.key.get_pressed()
    if keys[pygame.K_SPACE] and is_on_floor():
        velocity_vect.y = 200 * px_scale * dt
        player_pos.y -= 1
    if keys[pygame.K_s] and not is_on_floor():
        player_pos.y += 1 * px_scale * dt
    if keys[pygame.K_a]:
        player_pos.x -= 300 * dt
    if keys[pygame.K_d]:
        player_pos.x += 300 * dt

    # Apply velocity to position
    player_pos = pygame.Vector2(player_pos.x + (velocity_vect.x * dt), player_pos.y - (velocity_vect.y * dt))


    # Draw text
    text = font.render(f'x: {player_pos.x}\ny: {player_pos.y}\nx speed: {velocity_vect.x}\ny speed: {velocity_vect.y}', True, "white")
    screen.blit(text, textRect)

    # flip() the display to put your work on screen
    pygame.display.flip()

    # limits FPS to 60
    # dt is delta time in seconds since last frame, used for framerate-
    # independent physics.
    dt = clock.tick(60) / 1000

pygame.quit()


