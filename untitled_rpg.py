import pygame
import sys
import os
from player import player

player = player(pos=(400, 300))
all_sprites = pygame.sprite.Group(player)

dt = clock.tick(FPS)/1000
all_sprites.update(dt)

screen.fill((0,0,0))
all_sprites.draw(screen)
pygame.display.flip()