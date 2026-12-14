import pygame
import random

pygame.init()

SCREEN_WIDTH = 600
SCREEN_HEIGHT = 400
MOVEMENT_SPEED = 5
FONT_SIZE = 72

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Sprite Collision")

background = pygame.transform.scale(
    pygame.image.load("bg.jpg"),
    (SCREEN_WIDTH, SCREEN_HEIGHT)
)

font = pygame.font.SysFont("Times New Roman", FONT_SIZE)
clock = pygame.time.Clock()

class Sprite(pygame.sprite.Sprite):
    def __init__(self, color):
        super().__init__()
        self.image = pygame.Surface((50, 50))
        self.image.fill("dodgerblue")
        pygame.draw.rect(self.image, color, (5, 5, 40, 40))
        self.rect = self.image.get_rect(
            center=(random.randint(50, 550),
                    random.randint(50, 350))
        )

    def move(self, dx, dy):
        self.rect.x = max(0, min(550, self.rect.x + dx))
        self.rect.y = max(0, min(350, self.rect.y + dy))

all_sprites = pygame.sprite.Group()

sprite1 = Sprite("black")
sprite2 = Sprite("red")

all_sprites.add(sprite1, sprite2)

running = True
won = False

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    if not won:
        keys = pygame.key.get_pressed()
        dx = (keys[pygame.K_RIGHT] - keys[pygame.K_LEFT]) * MOVEMENT_SPEED
        dy = (keys[pygame.K_DOWN] - keys[pygame.K_UP]) * MOVEMENT_SPEED

        sprite1.move(dx, dy)

        if sprite1.rect.colliderect(sprite2.rect):
            all_sprites.remove(sprite2)
            won = True

    screen.blit(background, (0, 0))
    all_sprites.draw(screen)

    if won:
        win_text = font.render("You win!", True, "black")
        pos = (
            (SCREEN_WIDTH - win_text.get_width()) // 2,
            (SCREEN_HEIGHT - win_text.get_height()) // 2
        )
        screen.blit(win_text, pos)

    pygame.display.flip()
    clock.tick(90)

pygame.quit()

            





            
