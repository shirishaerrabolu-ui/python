
import pygame
import random

pygame.init()

screen = pygame.display.set_mode((600, 500))
pygame.display.set_caption("Pet Food Collection Game")

clock = pygame.time.Clock()
font = pygame.font.Font(None, 36)

# Colors
WHITE = (255, 255, 255)
BROWN = (139, 69, 19)
YELLOW = (255, 220, 0)
PINK = (255, 100, 150)
BLUE = (100, 180, 255)

# Pet
pet = pygame.Rect(260, 420, 80, 50)
speed = 6

# Food
food = pygame.Rect(random.randint(0, 570), 0, 30, 30)
food_speed = 4

score = 0
lives = 3
running = True

while running:
    screen.fill(BLUE)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()

    if keys[pygame.K_LEFT] and pet.left > 0:
        pet.x -= speed

    if keys[pygame.K_RIGHT] and pet.right < 600:
        pet.x += speed

    # Move food
    food.y += food_speed

    # Collect food
    if pet.colliderect(food):
        score += 1
        food.x = random.randint(0, 570)
        food.y = 0

    # Miss food
    if food.y > 500:
        lives -= 1
        food.x = random.randint(0, 570)
        food.y = 0

    # Draw pet
    pygame.draw.rect(screen, BROWN, pet)
    pygame.draw.circle(screen, PINK, (pet.centerx, pet.top), 15)
    pygame.draw.circle(screen, WHITE, (pet.centerx - 15, pet.centery), 5)
    pygame.draw.circle(screen, WHITE, (pet.centerx + 15, pet.centery), 5)

    # Draw food
    pygame.draw.circle(screen, YELLOW, food.center, 15)

    # Display score and lives
    screen.blit(font.render(f"Score: {score}", True, WHITE), (10, 10))
    screen.blit(font.render(f"Lives: {lives}", True, WHITE), (470, 10))

    if lives <= 0:
        screen.blit(
            font.render("GAME OVER!", True, WHITE),
            (210, 230)
        )
        pygame.display.update()
        pygame.time.delay(2000)
        running = False

    pygame.display.update()
    clock.tick(60)

pygame.quit()
