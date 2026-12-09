
import pygame, random
pygame.init()

screen = pygame.display.set_mode((500, 400))
clock = pygame.time.Clock()

class Sprite(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.Surface((40, 40))
        self.image.fill("yellow")
        self.rect = self.image.get_rect(center=(250, 200))
        self.v = [3, 3]

    def update(self):
        self.rect.move_ip(self.v)
        if not screen.get_rect().contains(self.rect):
            self.v[0] *= -1
            self.v[1] *= -1
            self.image.fill(random.choice(["red", "blue", "green"]))

sprites = pygame.sprite.Group(Sprite())
running = True

while running:
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            running = False
    screen.fill("white")
    sprites.update()
    sprites.draw(screen)
    pygame.display.flip()
    clock.tick(60)

pygame.quit()

