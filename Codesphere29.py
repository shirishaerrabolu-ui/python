
import pygame
import random

pygame.init()

screen = pygame.display.set_mode((600, 400))
pygame.display.set_caption("Mini Sprite Adventure")
clock = pygame.time.Clock()

player = pygame.Rect(50, 50, 40, 40)
coin = pygame.Rect(300, 200, 20, 20)
enemy = pygame.Rect(400, 150, 35, 35)

speed = 5
score = 0
running = True
font = pygame.font.Font(None, 30)

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()

    if keys[pygame.K_LEFT]:
        player.x -= speed
    if keys[pygame.K_RIGHT]:
        player.x += speed
    if keys[pygame.K_UP]:
        player.y -= speed
    if keys[pygame.K_DOWN]:
        player.y += speed

    player.clamp_ip(screen.get_rect())

    if player.colliderect(coin):
        score += 1
        coin.topleft = (random.randint(0, 580),
                        random.randint(0, 380))

    if player.colliderect(enemy):
        score = 0
        player.topleft = (50, 50)

    screen.fill((35, 45, 75))
    pygame.draw.rect(screen, "cyan", player)
    pygame.draw.ellipse(screen, "yellow", coin)
    pygame.draw.rect(screen, "red", enemy)

    text = font.render(f"Score: {score}", True, "white")
    screen.blit(text, (10, 10))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
