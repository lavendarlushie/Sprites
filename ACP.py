import pygame
pygame.init()

screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Two Moving Sprites")

WHITE = (255, 255, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)

player = pygame.Rect(100, 100, 60, 60)
enemy = pygame.Rect(400, 300, 80, 80)

player_speed_x = 5
player_speed_y = 5
enemy_speed_x = 4
enemy_speed_y = 4

player_color = RED
enemy_color = BLUE

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    player.x += player_speed_x
    player.y += player_speed_y

    enemy.x += enemy_speed_x
    enemy.y += enemy_speed_y

    if player.left <= 0 or player.right >= 800:
        player_speed_x = -player_speed_x
        player_color = GREEN if player_color == RED else RED

    if player.top <= 0 or player.bottom >= 600:
        player_speed_y = -player_speed_y
        player_color = GREEN if player_color == RED else RED

    if enemy.left <= 0 or enemy.right >= 800:
        enemy_speed_x = -enemy_speed_x
        enemy_color = YELLOW if enemy_color == BLUE else BLUE

    if enemy.top <= 0 or enemy.bottom >= 600:
        enemy_speed_y = -enemy_speed_y
        enemy_color = YELLOW if enemy_color == BLUE else BLUE

    screen.fill(WHITE)

    pygame.draw.rect(screen, player_color, player)
    pygame.draw.rect(screen, enemy_color, enemy)

    pygame.display.flip()
    pygame.time.Clock().tick(60)

pygame.quit()
