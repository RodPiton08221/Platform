import pygame
import time

WIDTH, HEIGHT = 800, 600 # Set the display window size

WIN = pygame.display.set_mode((WIDTH, HEIGHT)) # Set the display window size
pygame.display.set_caption("Platformer") # Set the window title

PG = pygame.transform.scale(pygame.image.load("pg.jpg"), (WIDTH, HEIGHT)) # Load and scale the background image

PLAYER_WIDTH = 40

PLAYER_HEIGHT = 40

PLAYER_VEL = 5  # Player velocity for movement

def draw(player,obstacle):  # Pass player and obstacles as arguments

        WIN.blit(PG, (0, 0))  # Draw the background image
        pygame.draw.rect(WIN, (255, 0, 0), player) # Draw the player rectangle
        pygame.draw.rect(WIN, (0, 255, 0), obstacle) # Draw the obstacle rectangle
        pygame.display.update() # Update the display to show the changes

def main():
    obstacle = pygame.Rect(300, HEIGHT - PLAYER_HEIGHT, PLAYER_WIDTH, PLAYER_HEIGHT)
    run = True

    player = pygame.Rect(200, HEIGHT - PLAYER_HEIGHT, PLAYER_WIDTH, PLAYER_HEIGHT)
    clock = pygame.time.Clock()

    GRAVITY = 1
    jump_vel = -15
    y_vel = 0
    is_jumping = False

    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False

        keys = pygame.key.get_pressed()
        # Move left
        if keys[pygame.K_LEFT] and player.x - PLAYER_VEL >= 0:
            next_rect = player.move(-PLAYER_VEL, 0)
            if not next_rect.colliderect(obstacle):
                player.x -= PLAYER_VEL
            else:
                player.left = obstacle.right  # Snap to the right side of the obstacle

        # Move right
        if keys[pygame.K_RIGHT] and player.x + PLAYER_VEL + player.width <= WIDTH:
            next_rect = player.move(PLAYER_VEL, 0)
            if not next_rect.colliderect(obstacle):
                player.x += PLAYER_VEL
            else:
                player.right = obstacle.left  # Snap to the left side of the obstacle

        # Jump logic
        if keys[pygame.K_UP] and not is_jumping:
            y_vel = jump_vel
            is_jumping = True

        prev_bottom = player.bottom - y_vel  # Store previous bottom position

        # Apply gravity
        player.y += y_vel
        if is_jumping:
            y_vel += GRAVITY

        # Collision with obstacle
        if player.colliderect(obstacle):
            # Landing on top
            if prev_bottom <= obstacle.top and y_vel > 0 and \
               player.right > obstacle.left and player.left < obstacle.right:
                player.bottom = obstacle.top
                is_jumping = False
                y_vel = 0
            # Hitting from the left
            elif player.right > obstacle.left and player.left < obstacle.left and \
                 prev_bottom > obstacle.top:
                player.right = obstacle.left
            # Hitting from the right
            elif player.left < obstacle.right and player.right > obstacle.right and \
                 prev_bottom > obstacle.top:
                player.left = obstacle.right
        else:
            # If not standing on ground or obstacle, keep falling
            if player.y + player.height < HEIGHT:
                is_jumping = True

        # Check if player is on the ground
        if player.y + player.height >= HEIGHT:
            player.y = HEIGHT - player.height
            is_jumping = False
            y_vel = 0

        draw(player, obstacle)
        clock.tick(60)

    pygame.quit()


if __name__ == "__main__": # If this script is run directly, start the main function
    main()