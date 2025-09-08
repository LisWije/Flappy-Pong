import pygame
import sys

pygame.init()
screen = pygame.display.set_mode((800,600))
pygame.display.set_caption("Flappy Pong 2 Player")
left_paddle = pygame.Rect(10,250,10,120)
right_paddle = pygame.Rect(780,250,10,120)
ball = pygame.Rect(400,300,20,20)

ball_speed_x = 5
ball_speed_y = 5

# Paddle jump variables
left_y_velocity = 0
right_y_velocity = 0
GRAVITY = 1
JUMP_STRENGTH = 10.5
left_on_ground = True
right_on_ground = True

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()
    if keys[pygame.K_ESCAPE]:
        running = False

    # Left paddle jump
    if keys[pygame.K_w]:
        left_y_velocity = -JUMP_STRENGTH

    # Right paddle flap (jump anytime)
    if keys[pygame.K_UP]:
        right_y_velocity = -JUMP_STRENGTH

    # Regular movement
    if keys[pygame.K_s]:
        left_paddle.y +=6
    if keys[pygame.K_DOWN]:
        right_paddle.y +=6

    # Apply gravity and update paddles
    left_paddle.y += left_y_velocity
    left_y_velocity += GRAVITY
    right_paddle.y += right_y_velocity
    right_y_velocity += GRAVITY

    # Check if paddles are on the ground
    if left_paddle.bottom >= 600:
        left_paddle.bottom = 600
        left_y_velocity = 0
        left_on_ground = True
    if right_paddle.bottom >= 600:
        right_paddle.bottom = 600
        right_y_velocity = 0
        right_on_ground = True

    # Prevent paddles from going above the screen
    if left_paddle.top < 0:
        left_paddle.top = 0
        left_y_velocity = 0
    if right_paddle.top < 0:
        right_paddle.top = 0
        right_y_velocity = 0

    # Ball collision with paddles
    if ball.colliderect(left_paddle) or ball.colliderect(right_paddle):
        ball_speed_x *= -1
    if ball.x + ball.width > screen.get_width() or ball.x < 0:
        running = False
    if ball.y + ball.height > screen.get_height() or ball.y < 0:
        ball_speed_y *= -1

    ball.x += ball_speed_x
    ball.y += ball_speed_y

    screen.fill((130, 209, 199))
    pygame.draw.rect(screen, (255, 255, 255), left_paddle)
    pygame.draw.rect(screen, (255, 255, 255), right_paddle)
    pygame.draw.ellipse(screen, (255, 255, 255), ball)
    pygame.display.flip()

pygame.quit()
sys.exit()