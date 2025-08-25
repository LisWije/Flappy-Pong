import pygame
import sys

pygame.init()
screen = pygame.display.set_mode((800,600))
paddle = pygame.Rect(10,250,10,100)

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    if pygame.key.get_pressed()[pygame.K_ESCAPE]:
        running = False
    if pygame.key.get_pressed()[pygame.K_UP]:
        paddle.y -=5
    if pygame.key.get_pressed()[pygame.K_DOWN]:
        paddle.y +=5

    screen.fill((130, 209, 199))
    pygame.draw.rect(screen, (255, 255, 255), paddle)
    pygame.display.flip()

pygame.quit()
sys.exit()