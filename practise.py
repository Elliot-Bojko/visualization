import numpy as np
import pygame


# Pygame init
pygame.init()
screen = pygame.display.set_mode((1280, 720))
clock = pygame.time.Clock()
running = True
dt = 0
ball_colour = "red"

floor = pygame.Rect(0, screen.get_height() - 80, screen.get_width(), 80)


player_pos = pygame.Vector2(screen.get_width() / 2, screen.get_height() / 2)
velocity_vect = pygame.Vector2(0,0)


def is_on_floor ():
    if player_pos.y >= screen.get_height() - 40 - 80:
        return True
    else:
        return False

pygame.draw.rect(screen, "white", floor)
while running:
    # poll for events
    # pygame.QUIT event means the user clicked X to close your window
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    
    # Fill the screen with dark grey colour to wipe away anything from last frame
    screen.fill((18,19,20))


    
    if is_on_floor():
        ball_colour = "purple"
    else:
        ball_colour = "red"

    pygame.draw.rect(screen, "white", floor)

    pygame.draw.circle(screen, ball_colour, player_pos, 40)



    keys = pygame.key.get_pressed()
    if keys[pygame.K_SPACE]:
        player_pos.y -= 300 * dt
    if keys[pygame.K_s] and not is_on_floor():
        player_pos.y += 300 * dt
    if keys[pygame.K_a]:
        player_pos.x -= 300 * dt
    if keys[pygame.K_d]:
        player_pos.x += 300 * dt
    if is_on_floor():
        player_pos.y = screen.get_height() - 80 - 40



    # flip() the display to put your work on screen
    pygame.display.flip()

    # limits FPS to 60
    # dt is delta time in seconds since last frame, used for framerate-
    # independent physics.
    dt = clock.tick(60) / 1000

pygame.quit()


