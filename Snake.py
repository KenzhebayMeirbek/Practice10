import pygame
import random

pygame.init()

WIDTH, HEIGHT = 800, 800
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake")

clock = pygame.time.Clock()

BLOCK = 25 

snake = [(100, 100)]
dx, dy = BLOCK, 0

def spawn_food():
    while True:
        x = random.randrange(0, WIDTH, BLOCK)
        y = random.randrange(0, HEIGHT, BLOCK)
        if (x, y) not in snake:
            return (x, y)

food = spawn_food()

score = 0
level = 1
speed = 10

font = pygame.font.SysFont(None, 30)

running = True
while running:
    screen.fill((0, 0, 0))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and dx == 0:
        dx, dy = -BLOCK, 0
    if keys[pygame.K_RIGHT] and dx == 0:
        dx, dy = BLOCK, 0
    if keys[pygame.K_UP] and dy == 0:
        dx, dy = 0, -BLOCK
    if keys[pygame.K_DOWN] and dy == 0:
        dx, dy = 0, BLOCK

    new_head = (snake[0][0] + dx, snake[0][1] + dy)

    if (new_head[0] < 0 or new_head[0] >= WIDTH or
        new_head[1] < 0 or new_head[1] >= HEIGHT):
        running = False

    if new_head in snake:
        running = False

    snake.insert(0, new_head)

    if new_head == food:
        score += 1
        food = spawn_food()

        level = score // 3 + 1
        speed = 10 + level * 2
    else:
        snake.pop()

    for segment in snake:
        pygame.draw.rect(screen, (0, 255, 0), (*segment, BLOCK, BLOCK))

    pygame.draw.rect(screen, (255, 0, 0), (*food, BLOCK, BLOCK))

    text = font.render(f"Score: {score}  Level: {level}", True, (255, 255, 255))
    screen.blit(text, (10, 10))

    pygame.display.flip()
    clock.tick(speed)

pygame.quit()