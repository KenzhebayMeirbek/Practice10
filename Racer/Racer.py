import pygame
import random

pygame.init()

WIDTH, HEIGHT = 400, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Racer")

clock = pygame.time.Clock()

road_img = pygame.image.load("road.png")
road_img = pygame.transform.scale(road_img, (WIDTH, HEIGHT))

car_img = pygame.image.load("car.png")
car_img = pygame.transform.scale(car_img, (70, 140))

car = pygame.Rect(180, 400, 50, 80)
car_speed = 5

coins = []
coin_size = 20
coin_speed = 5
spawn_timer = 0

score = 0
font = pygame.font.SysFont(None, 36)

road_y = 0

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        car.x -= car_speed
    if keys[pygame.K_RIGHT]:
        car.x += car_speed

    if car.x < 0:
        car.x = 0
    if car.x > WIDTH - car.width:
        car.x = WIDTH - car.width

    road_y += 5
    if road_y >= HEIGHT:
        road_y = 0

    screen.blit(road_img, (0, road_y))
    screen.blit(road_img, (0, road_y - HEIGHT))

    spawn_timer += 1
    if spawn_timer > 40:
        x = random.randint(80, WIDTH - 80)
        coins.append(pygame.Rect(x, -20, coin_size, coin_size))
        spawn_timer = 0

    for coin in coins[:]:
        coin.y += coin_speed 

        if car.colliderect(coin):
            coins.remove(coin)
            score += 1 

        elif coin.y > HEIGHT:
            coins.remove(coin)

    for coin in coins:
        pygame.draw.circle(screen, (255, 215, 0), coin.center, coin_size // 2)

    screen.blit(car_img, (car.x, car.y))

    text = font.render(f"Coins: {score}", True, (255, 255, 255))
    screen.blit(text, (WIDTH - 150, 10))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()