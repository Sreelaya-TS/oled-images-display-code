import pygame
import serial
import time
import random

# ---------- SERIAL ----------
ser = serial.Serial('COM6', 9600, timeout=0.01)
time.sleep(2)

# ---------- GAME ----------
pygame.init()
WIDTH, HEIGHT = 800, 300
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Dino Game")

clock = pygame.time.Clock()
FONT = pygame.font.SysFont(None, 30)

# ---------- COLORS ----------
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GROUND_Y = 220

# ---------- DINO ----------
dino_run_images = [pygame.Surface((40, 40)), pygame.Surface((40, 40))]
dino_run_images[0].fill((0, 0, 0))
dino_run_images[1].fill((50, 50, 50))
dino_index = 0
dino_y = GROUND_Y
velocity = 0
jumping = False
ANIM_TIMER = 0

# ---------- CACTUS ----------
cacti = []
CACTUS_WIDTH, CACTUS_HEIGHT = 20, 40
CACTUS_SPAWN_TIME = 1500  # ms
pygame.time.set_timer(pygame.USEREVENT, CACTUS_SPAWN_TIME)

# ---------- SCORE ----------
score = 0

running = True
while running:
    dt = clock.tick(60)  # Frame rate

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        # Spawn cactus
        if event.type == pygame.USEREVENT:
            cacti.append([WIDTH, GROUND_Y + 0])

    # ----- READ SERIAL -----
    try:
        data = ser.readline().decode().strip()
    except:
        data = ""

    if data == "JUMP" and not jumping:
        velocity = -15
        jumping = True

    # ----- PHYSICS -----
    dino_y += velocity
    velocity += 1
    if dino_y >= GROUND_Y:
        dino_y = GROUND_Y
        velocity = 0
        jumping = False

    # ----- ANIMATION -----
    ANIM_TIMER += dt
    if ANIM_TIMER > 200 and not jumping:
        dino_index = (dino_index + 1) % len(dino_run_images)
        ANIM_TIMER = 0

    # ----- MOVE CACTUS -----
    for cactus in cacti:
        cactus[0] -= 5

    # Remove off-screen cacti
    cacti = [c for c in cacti if c[0] + CACTUS_WIDTH > 0]

    # ----- COLLISION -----
    dino_rect = pygame.Rect(100, dino_y, 40, 40)
    for cactus in cacti:
        cactus_rect = pygame.Rect(cactus[0], cactus[1], CACTUS_WIDTH, CACTUS_HEIGHT)
        if dino_rect.colliderect(cactus_rect):
            running = False  # Game over

    # ----- SCORE -----
    score += dt / 100
    score_text = FONT.render(f"Score: {int(score)}", True, BLACK)

    # ----- DRAW -----
    screen.fill(WHITE)
    # Draw dino
    screen.blit(dino_run_images[dino_index], (100, dino_y))
    # Draw cacti
    for cactus in cacti:
        pygame.draw.rect(screen, (0, 150, 0), (cactus[0], cactus[1], CACTUS_WIDTH, CACTUS_HEIGHT))
    # Draw score
    screen.blit(score_text, (10, 10))

    pygame.display.update()

pygame.quit()
ser.close()
print("Game Over! Score:", int(score))
