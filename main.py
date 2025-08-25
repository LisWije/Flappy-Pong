import pygame
import sys

pygame.init()
screen = pygame.display.set_mode((800,600))

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    if pygame.key.get_pressed()[pygame.K_ESCAPE]:
        running = False


    screen.fill((130, 209, 199))
    pygame.display.flip()

pygame.quit()
sys.exit()