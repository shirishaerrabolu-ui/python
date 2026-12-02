import pygame

pygame.init()

window = pygame.display.set_mode((400, 400))
pygame.display.set_caption("Hollow and Solid Ball")

GREEN = (0, 255, 0)
WHITE = (255, 255, 255)

done = False

while not done:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True

    window.fill(WHITE)

    pygame.draw.circle(window, GREEN, (300, 300), 50)
    pygame.draw.circle(window, GREEN, (100, 100), 50, 3)

    pygame.display.update()

pygame.quit()