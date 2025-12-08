import pygame
import sys
#©LISATH WIJEKOON 2025 ALL RIGHTS RESERVED
print("Game started!")
pygame.init()
pygame.font.init()
font_path = "Users/lisathwijekoon/Library/CloudStorage/OneDrive-education.wa.edu.au/High School/Year 7/Math/Python Projects/Flappy Pong/arial.ttf"
font_size = 30
my_font = pygame.font.Font("arial.ttf", font_size)
last_touch = 'none'
screen = pygame.display.set_mode((800,600))
pygame.display.set_caption("Flappy Pong 2 Player")
text = pygame.font.Font(None, 30)
left_paddle = pygame.Rect(10,250,10,120)
right_paddle = pygame.Rect(780,250,10,120)
ball = pygame.Rect(400,300,20,20)
clock = pygame.time.Clock()
left_score = 0
right_score = 0
#©LISATH WIJEKOON 2025 ALL RIGHTS RESERVED
#©LISATH WIJEKOON 2025 ALL RIGHTS RESERVED
ball_speed_x = 5
ball_speed_y = 5
#©LISATH WIJEKOON 2025 ALL RIGHTS RESERVED
#©LISATH WIJEKOON 2025 ALL RIGHTS RESERVED
#©LISATH WIJEKOON 2025 ALL RIGHTS RESERVED
left_y_velocity = 0
right_y_velocity = 0
GRAVITY = 1
JUMP_STRENGTH = 10.5
left_on_ground = True
right_on_ground = True
#©LISATH WIJEKOON 2025 ALL RIGHTS RESERVED
#©LISATH WIJEKOON 2025 ALL RIGHTS RESERVED
running = True
while running:
    dt = clock.tick(60)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
  #©LISATH WIJEKOON 2025 ALL RIGHTS RESERVED
    keys = pygame.key.get_pressed()
    if keys[pygame.K_ESCAPE]:
        running = False
 #©LISATH WIJEKOON 2025 ALL RIGHTS RESERVED
 #©LISATH WIJEKOON 2025 ALL RIGHTS RESERVED
    if keys[pygame.K_w]:
        left_y_velocity = -JUMP_STRENGTH
 #©LISATH WIJEKOON 2025 ALL RIGHTS RESERVED
 #©LISATH WIJEKOON 2025 ALL RIGHTS RESERVED
    if keys[pygame.K_UP]:
        right_y_velocity = -JUMP_STRENGTH
 #©LISATH WIJEKOON 2025 ALL RIGHTS RESERVED
 #©LISATH WIJEKOON 2025 ALL RIGHTS RESERVED
    if keys[pygame.K_s]:
        left_paddle.y +=6
    if keys[pygame.K_DOWN]:
        right_paddle.y +=6
 #©LISATH WIJEKOON 2025 ALL RIGHTS RESERVED
 #©LISATH WIJEKOON 2025 ALL RIGHTS RESERVED
    left_paddle.y += left_y_velocity
    left_y_velocity += GRAVITY
    right_paddle.y += right_y_velocity
    right_y_velocity += GRAVITY
 #©LISATH WIJEKOON 2025 ALL RIGHTS RESERVED
 #©LISATH WIJEKOON 2025 ALL RIGHTS RESERVED
    if left_paddle.bottom >= 600:
        left_paddle.bottom = 600
        left_y_velocity = 0
        left_on_ground = True
    if right_paddle.bottom >= 600:
        right_paddle.bottom = 600
        right_y_velocity = 0
        right_on_ground = True
 #©LISATH WIJEKOON 2025 ALL RIGHTS RESERVED
 #©LISATH WIJEKOON 2025 ALL RIGHTS RESERVED
    if left_paddle.top < 0:
        left_paddle.top = 0
        left_y_velocity = 0
    if right_paddle.top < 0:
        right_paddle.top = 0
        right_y_velocity = 0
 #©LISATH WIJEKOON 2025 ALL RIGHTS RESERVED
 #©LISATH WIJEKOON 2025 ALL RIGHTS RESERVED
    if ball.colliderect(left_paddle):
        ball_speed_x *= -1
        last_touch = 'left'
        ball_speed_x += 0.1
        ball_speed_y += 0.1       
    elif ball.colliderect(right_paddle):
        ball_speed_x *= -1
        last_touch = 'right'
        ball_speed_x += 0.1
        ball_speed_y += 0.1
#©LISATH WIJEKOON 2025 ALL RIGHTS RESERVED     
    if ball.x + ball.width > screen.get_width() or ball.x < 0:
        if last_touch == 'left':
            left_score = left_score + 1
            ball.x, ball.y = 400, 300
            last_touch = 'none'
            ball_speed_x *= -1
            ball_speed_y *= -1
            ball_speed_x = 5
            ball_speed_y = 5
        if last_touch == 'right':
            right_score = right_score + 1
            ball.x, ball.y = 400, 300
            last_touch = 'none'
            ball_speed_x *= -1
            ball_speed_y *= -1
            ball_speed_x = 5
            ball_speed_y = 5
        if last_touch == 'none':
            ball.x, ball.y = 400, 300
            ball_speed_x *= -1
            ball_speed_y *= -1
            ball_speed_x = 5
            ball_speed_y = 5
    if ball.y + ball.height > screen.get_height() or ball.y < 0:
        ball_speed_y *= -1
#©LISATH WIJEKOON 2025 ALL RIGHTS RESERVED
#©LISATH WIJEKOON 2025 ALL RIGHTS RESERVED
 #©LISATH WIJEKOON 2025 ALL RIGHTS RESERVED
    ball.x += ball_speed_x
    ball.y += ball_speed_y
 #©LISATH WIJEKOON 2025 ALL RIGHTS RESERVED
 #©LISATH WIJEKOON 2025 ALL RIGHTS RESERVED
#©LISATH WIJEKOON 2025 ALL RIGHTS RESERVED
#©LISATH WIJEKOON 2025 ALL RIGHTS RESERVED
#©LISATH WIJEKOON 2025 ALL RIGHTS RESERVED
#©LISATH WIJEKOON 2025 ALL RIGHTS RESERVED
    screen.fill((130, 209, 199))
    pygame.draw.rect(screen, (255, 255, 255), left_paddle)
    pygame.draw.rect(screen, (255, 255, 255), right_paddle)
    pygame.draw.ellipse(screen, (255, 255, 255), ball)
    text_surface = my_font.render(last_touch, True, (255, 255, 255)) # Text, Anti-aliasing, Color
    text_surface2 = my_font.render(f"left: {(str(left_score))}", True, (255, 255, 255)) # Text, Anti-aliasing, Color
    text_surface3 = my_font.render(f"right: {(str(right_score))}", True, (255, 255, 255)) # Text, Anti-aliasing, Color
    screen.blit(text_surface, (10, 10))
    screen.blit(text_surface2, (10, 50))
    screen.blit(text_surface3, (10, 90))
    pygame.display.flip()
#©LISATH WIJEKOON 2025 ALL RIGHTS RESERVED
#©LISATH WIJEKOON 2025 ALL RIGHTS RESERVED
pygame.quit()
sys.exit()
#©LISATH WIJEKOON 2025 ALL RIGHTS RESERVED