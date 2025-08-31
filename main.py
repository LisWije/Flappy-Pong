import pygame
import sys

pygame.init()
screen = pygame.display.set_mode((800,600))
pygame.display.set_caption("Ping Pong 2 Player")
left_paddle = pygame.Rect(10,250,10,120)
right_paddle = pygame.Rect(780,250,10,120)
ball = pygame.Rect(400,300,20,20)

ball_speed_x = 5
ball_speed_y = 5

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    if pygame.key.get_pressed()[pygame.K_ESCAPE]:
        running = False
    if pygame.key.get_pressed()[pygame.K_w]:
        left_paddle.y -=6
    if pygame.key.get_pressed()[pygame.K_s]:
        left_paddle.y +=6
    if pygame.key.get_pressed()[pygame.K_UP]:
        right_paddle.y -=6
    if pygame.key.get_pressed()[pygame.K_DOWN]:
        right_paddle.y +=6
    
    if ball.colliderect(left_paddle) or ball.colliderect(right_paddle):
        ball_speed_x *= -1
        ball_speed_y *= 1

    if ball.x + ball.width > screen.get_width() or ball.x < 0:
        running = False
    if ball.y + ball.height > screen.get_height() or ball.y < 0:
        ball_speed_y *= -1

        if left_paddle.left < 0:
            left_paddle.left = 0
    if right_paddle.right > 800:
        right_paddle.right = 800
    if left_paddle.top < 0:
        left_paddle.top = 0
    if left_paddle.bottom > 600:
        left_paddle.bottom = 600

        if right_paddle.left < 0:
            right_paddle.left = 0
    if right_paddle.right > 800:
        right_paddle.right = 800
    if left_paddle.top < 0:
        left_paddle.top = 0
    if left_paddle.bottom > 600:
        left_paddle.bottom = 600

 

    ball.x += ball_speed_x
    ball.y += ball_speed_y

    screen.fill((130, 209, 199))
    pygame.draw.rect(screen, (255, 255, 255), left_paddle)
    pygame.draw.rect(screen, (255, 255, 255), right_paddle)
    pygame.draw.ellipse(screen, (255, 255, 255), ball)
    pygame.display.flip()

pygame.quit()
sys.exit()