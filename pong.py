import pygame
import random

SCREEN_WIDTH = 900
SCREEN_HEIGHT = 720
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)

def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption('pong')
    
    pdl1 = pygame.Rect(30, 0, 7, 100)
    pdl2 = pygame.Rect(SCREEN_WIDTH -50, 0, 7, 100)
    pdl1_move = 0
    pdl2_move = 0
    ball_rect = pygame.Rect( SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2, 25, 25)
    
    ball_accelx = random.uniform(0.2, 0.4)
    ball_accely = random.uniform(0.2, 0.4)
    # randomize the direction of the ball
    if random.randint(1, 2) == 1:
        ball_accelx *= -1
    if random.randint(1, 2) == 1:
        ball_accely *= -1
        
    clock = pygame.time.Clock()
    started = False
    
    while True:
        screen.fill(BLACK)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    started = True
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_w:
                    pdl1_move = -0.5
                if event.key == pygame.K_s:
                    pdl1_move = 0.5
                if event.key == pygame.K_UP:
                    pdl2_move = -0.5
                if event.key == pygame.K_DOWN:
                    pdl2_move = 0.5
            if event.type == pygame.KEYUP:
                if event.key == pygame.K_w or event.key == pygame.K_s:
                    pdl1_move = 0
                if event.key == pygame.K_UP or event.key == pygame.K_DOWN:
                    pdl2_move = 0
            pygame.draw.rect(screen, WHITE, pdl1)
            pygame.draw.rect(screen, WHITE, pdl2)
            pygame.draw.rect(screen, WHITE, ball_rect)
                
            pygame.display.update()
            
        if not started:
            font = pygame.font.SysFont('consolas', 30)
            text = font.render('press space to start', True, WHITE)
            text_rect = text.get_rect()
            text_rect.center = (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)
            screen.blit(text, text_rect)
            
            pygame.display.flip()
            clock.tick(60)
            
        if ball_rect.left <= 0 or ball_rect.left >= SCREEN_WIDTH:
            return
        if ball_rect.top < 0:
            ball_accely *= -1
            ball_rect.top = 0
        if ball_rect.bottom > SCREEN_HEIGHT - ball_rect.height:
            ball_accely *= -1
            ball_rect.top = SCREEN_HEIGHT - ball_rect.height -30
        if pdl1.colliderect(ball_rect) and pdl1.left < ball_rect.left:
            ball_accelx *= -1
            ball_rect.left += 5
        if pdl2.colliderect(ball_rect) and pdl2.left > ball_rect.left:
            ball_accelx *= -1
            ball_rect.left -= 5
        if started:
            delta_time = clock.tick(60)
            ball_rect.left += ball_accelx * delta_time
            ball_rect.top += ball_accely * delta_time
            pdl1.top += pdl1_move * delta_time
            pdl2.top += pdl2_move * delta_time


            pygame.draw.rect(screen, WHITE, pdl1)
            pygame.draw.rect(screen, WHITE, pdl2)
            pygame.draw.rect(screen, WHITE, ball_rect)
                
            pygame.display.update()

        
if __name__ == '__main__':
  main()