import sys
import pygame
import random
from ursina import *

app = Ursina()
pygame.init()

screen = pygame.display.set_mode((800, 600))
clock = pygame.time.Clock()

season_colors = [(106, 168, 79), (56, 118, 29), (180, 115, 50), (225, 235, 245)]
season_index = 0
player = pygame.Rect(400, 300, 32, 32)
player_speed = 4
wood = 0
trees = []
for _ in range(15):
    trees.append(
        pygame.Rect(random.randint(40, 720), random.randint(40, 520), 32, 32)
    )
TILE_SIZE = 48
houses = {}
season_names = ["Spring", "Summer", "Autumn", "Winter"]
font = pygame.font.SysFont("arial", 22, bold=True)

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if event.type == pygame.KEYDOWN and event.key == pygame.K_RETURN:
            season_index = (season_index + 1) % 4
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            reach = player.inflate(24, 24)
            for tree in trees[:]:
                if reach.colliderect(tree):
                    trees.remove(tree)
                    wood += 5
                    break
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            mx, my = pygame.mouse.get_pos()
            col = mx // TILE_SIZE
            row = my // TILE_SIZE
            if wood >= 10 and (col, row) not in houses:
                wood -= 10
                houses[(col, row)] = "house"

    keys = pygame.key.get_pressed()
    if keys[pygame.K_w]:
        player.y -= player_speed
    if keys[pygame.K_s]:
        player.y += player_speed
    if keys[pygame.K_a]:
        player.x -= player_speed
    if keys[pygame.K_d]:
        player.x += player_speed
    player.clamp_ip(screen.get_rect())

    screen.fill(season_colors[season_index])
    pygame.draw.rect(screen, (50, 120, 220), player)
    for tree in trees:
        pygame.draw.rect(screen, (110, 70, 30), tree)
        pygame.draw.circle(screen, (34, 100, 34), tree.center, 16)
    for col, row in houses:
        house_rect = pygame.Rect(
            col * TILE_SIZE, row * TILE_SIZE, TILE_SIZE, TILE_SIZE
        )
        pygame.draw.rect(screen, (180, 60, 60), house_rect)
    hud_bar = pygame.Rect(0, 0, 800, 40)
    pygame.draw.rect(screen, (35, 35, 40), hud_bar)
    hud_text = (
        f"Season: {season_names[season_index]}  |  Wood: {wood}  |  Houses:"
        f" {len(houses)}"

    )
    text_surface = font.render(hud_text, True, (255, 255, 255))
    screen.blit(text_surface, (15, 8))
    pygame.display.flip()
    clock.tick(60)

    

