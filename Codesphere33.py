
import pygame
import random

pygame.init()

WIDTH = 800
HEIGHT = 600

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Space Invaders - Level Up")

clock = pygame.time.Clock()
font = pygame.font.Font(None, 36)
big_font = pygame.font.Font(None, 65)

# Colors
WHITE = (255, 255, 255)
GREEN = (0, 255, 100)
RED = (255, 50, 50)
BLUE = (50, 150, 255)
BLACK = (10, 10, 30)
YELLOW = (255, 220, 0)

# Player
player = pygame.Rect(370, 520, 60, 40)
player_speed = 6

# Groups
enemies = pygame.sprite.Group()
bullets = pygame.sprite.Group()
enemy_bullets = pygame.sprite.Group()

class Enemy(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.Surface((40, 35))
        self.image.fill(RED)
        self.rect = self.image.get_rect(topleft=(x, y))

class Bullet(pygame.sprite.Sprite):
    def __init__(self, x, y, color, speed):
        super().__init__()
        self.image = pygame.Surface((8, 18))
        self.image.fill(color)
        self.rect = self.image.get_rect(center=(x, y))
        self.speed = speed

    def update(self):
        self.rect.y += self.speed

        if self.rect.bottom < 0 or self.rect.top > HEIGHT:
            self.kill()

def create_enemies():
    enemies.empty()

    for row in range(4):
        for col in range(8):
            enemies.add(Enemy(70 + col * 80, 60 + row * 55))

def reset_game():
    global score, lives, enemy_speed, direction
    global game_over, won, last_shot, last_enemy_shot

    player.centerx = WIDTH // 2
    score = 0
    lives = 3
    enemy_speed = 2
    direction = 1
    game_over = False
    won = False
    last_shot = 0
    last_enemy_shot = 0

    bullets.empty()
    enemy_bullets.empty()
    create_enemies()

reset_game()

running = True

while running:
    screen.fill(BLACK)

    now = pygame.time.get_ticks()

    # Events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False

            if event.key == pygame.K_r and (game_over or won):
                reset_game()

    keys = pygame.key.get_pressed()

    if not game_over and not won:

        # Player movement
        if keys[pygame.K_LEFT] and player.left > 0:
            player.x -= player_speed

        if keys[pygame.K_RIGHT] and player.right < WIDTH:
            player.x += player_speed

        # Player shooting
        if keys[pygame.K_SPACE] and now - last_shot > 300:
            bullets.add(Bullet(player.centerx, player.top, GREEN, -9))
            last_shot = now

        # Enemy movement
        hit_wall = False

        for enemy in enemies:
            enemy.rect.x += enemy_speed * direction

            if enemy.rect.right >= WIDTH or enemy.rect.left <= 0:
                hit_wall = True

        if hit_wall:
            direction *= -1

            for enemy in enemies:
                enemy.rect.y += 20

        # Enemy shooting
        if enemies and now - last_enemy_shot > 800:
            shooter = random.choice(enemies.sprites())
            enemy_bullets.add(
                Bullet(shooter.rect.centerx, shooter.rect.bottom, RED, 5)
            )
            last_enemy_shot = now

        # Update bullets
        bullets.update()
        enemy_bullets.update()

        # Player bullets hit enemies
        hits = pygame.sprite.groupcollide(
            enemies, bullets, True, True
        )

        if hits:
            score += len(hits)
            enemy_speed = 2 + score // 10

        # Enemy bullets hit player
        if pygame.sprite.spritecollide(player, enemy_bullets, True):
            lives -= 1

        # Enemies reach player
        for enemy in enemies:
            if enemy.rect.bottom >= player.top:
                game_over = True

        if lives <= 0:
            game_over = True

        if len(enemies) == 0:
            won = True

    # Draw player
    pygame.draw.polygon(
        screen, BLUE,
        [(player.centerx, player.top),
         (player.left, player.bottom),
         (player.right, player.bottom)]
    )

    # Draw sprites
    enemies.draw(screen)
    bullets.draw(screen)
    enemy_bullets.draw(screen)

    # Score and lives
    screen.blit(font.render(f"Score: {score}", True, WHITE), (20, 15))
    screen.blit(font.render(f"Lives: {lives}", True, WHITE), (650, 15))

    # Game over
    if game_over:
        text = big_font.render("GAME OVER!", True, RED)
        screen.blit(text, text.get_rect(center=(400, 250)))

        restart = font.render("Press R to Restart", True, WHITE)
        screen.blit(restart, restart.get_rect(center=(400, 320)))

    # Victory
    if won:
        text = big_font.render("YOU WIN!", True, YELLOW)
        screen.blit(text, text.get_rect(center=(400, 250)))

        restart = font.render("Press R to Play Again", True, WHITE)
        screen.blit(restart, restart.get_rect(center=(400, 320)))

    pygame.display.update()
    clock.tick(60)

pygame.quit()
