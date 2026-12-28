
import pygame
import random

pygame.init()

screen = pygame.display.set_mode((600, 500))
pygame.display.set_caption("Add More Sprites")
clock = pygame.time.Clock()

class Sprite(pygame.sprite.Sprite):
    def __init__(self, color, x, y):
        super().__init__()
        self.image = pygame.Surface((50, 50))
        self.image.fill(color)
        self.rect = self.image.get_rect(center=(x, y))
        self.speed_x = random.choice([-3, 3])
        self.speed_y = random.choice([-3, 3])

    def update(self):
        self.rect.x += self.speed_x
        self.rect.y += self.speed_y

        if self.rect.left <= 0 or self.rect.right >= 600:
            self.speed_x *= -1

        if self.rect.top <= 0 or self.rect.bottom >= 500:
            self.speed_y *= -1

sprites = pygame.sprite.Group()

colors = ["red", "blue", "green", "yellow", "purple", "orange"]

for color in colors:
    sprite = Sprite(color, random.randint(50, 550), random.randint(50, 450))
    sprites.add(sprite)

running = True

while running:
    screen.fill("white")

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    sprites.update()
    sprites.draw(screen)

    pygame.display.update()
    clock.tick(60)

pygame.quit()
