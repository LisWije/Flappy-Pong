import pygame
import sys

pygame.init()
screen = pygame.display.set_mode((800,600))
left_paddle = pygame.Rect(10,250,10,120)
right_paddle = pygame.Rect(780,250,10,120)
ball = pygame.Rect(400,300,20,20)

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    if pygame.key.get_pressed()[pygame.K_ESCAPE]:
        running = False
    if pygame.key.get_pressed()[pygame.K_w]:
        left_paddle.y -=5
    if pygame.key.get_pressed()[pygame.K_s]:
        left_paddle.y +=5
    if pygame.key.get_pressed()[pygame.K_UP]:
        right_paddle.y -=5
    if pygame.key.get_pressed()[pygame.K_DOWN]:
        right_paddle.y +=5

    screen.fill((130, 209, 199))
    pygame.draw.rect(screen, (255, 255, 255), left_paddle)
    pygame.draw.rect(screen, (255, 255, 255), right_paddle)
    pygame.draw.ellipse(screen, (255, 255, 255), ball)
    pygame.display.flip()

pygame.quit()
sys.exit()