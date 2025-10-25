import math
import random
import pygame

# Initialize pygame
pygame.init()

# -------------------------------
# Game Constants
# -------------------------------
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 500
PLAYER_START_X = 370
PLAYER_START_Y = 400
BULLET_SPEED_Y = 10
ENEMY_SPEED_X = 3
ENEMY_DROP_Y = 40
COLLISION_DISTANCE = 27

# -------------------------------
# Screen setup
# -------------------------------
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Space Shooter 🚀")

# -------------------------------
# Load assets
# -------------------------------
background = pygame.image.load('C:/Users/PC/Downloads/download1.jpeg')

player_img = pygame.image.load('C:/Users/PC/Downloads/download__1_-removebg-preview.png')
playerX = PLAYER_START_X
playerY = PLAYER_START_Y
playerX_change = 0

enemy_img = pygame.image.load('C:/Users/PC/Downloads/download__2_-removebg-preview.png')
enemyX = random.randint(0, 736)
enemyY = random.randint(50, 150)
enemyX_change = ENEMY_SPEED_X
enemyY_change = ENEMY_DROP_Y

bullet_img = pygame.Surface((5, 15))  # simple yellow bullet
bullet_img.fill((255, 255, 0))
bulletX = 0
bulletY = PLAYER_START_Y
bulletY_change = BULLET_SPEED_Y
bullet_state = "ready"  # "ready" = not visible, "fire" = moving


# -------------------------------
# Helper Functions
# -------------------------------
def player(x, y):
    screen.blit(player_img, (x, y))


def enemy(x, y):
    screen.blit(enemy_img, (x, y))


def fire_bullet(x, y):
    global bullet_state
    bullet_state = "fire"
    screen.blit(bullet_img, (x + 27, y + 10))


def is_collision(enemyX, enemyY, bulletX, bulletY):
    """Calculate distance between bullet and enemy."""
    distance = math.sqrt((math.pow(enemyX - bulletX, 2)) + (math.pow(enemyY - bulletY, 2)))
    return distance < COLLISION_DISTANCE


# -------------------------------
# Game Loop
# -------------------------------
running = True
score = 0

while running:
    # Background
    screen.fill((0, 0, 0))
    screen.blit(background, (0, 0))

    # Check for events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # Movement keys
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                playerX_change = -5
            if event.key == pygame.K_RIGHT:
                playerX_change = 5
            if event.key == pygame.K_SPACE and bullet_state == "ready":
                bulletX = playerX
                fire_bullet(bulletX, bulletY)

        if event.type == pygame.KEYUP:
            if event.key in [pygame.K_LEFT, pygame.K_RIGHT]:
                playerX_change = 0

    # -------------------------------
    # Player movement
    # -------------------------------
    playerX += playerX_change
    playerX = max(0, min(playerX, SCREEN_WIDTH - 64))

    # -------------------------------
    # Enemy movement
    # -------------------------------
    enemyX += enemyX_change
    if enemyX <= 0:
        enemyX_change = ENEMY_SPEED_X
        enemyY += enemyY_change
    elif enemyX >= SCREEN_WIDTH - 64:
        enemyX_change = -ENEMY_SPEED_X
        enemyY += enemyY_change

    # -------------------------------
    # Bullet movement
    # -------------------------------
    if bullet_state == "fire":
        fire_bullet(bulletX, bulletY)
        bulletY -= bulletY_change

        # Reset bullet when it leaves screen
        if bulletY <= 0:
            bulletY = PLAYER_START_Y
            bullet_state = "ready"

    # -------------------------------
    # Collision detection
    # -------------------------------
    if is_collision(enemyX, enemyY, bulletX, bulletY):
        bulletY = PLAYER_START_Y
        bullet_state = "ready"
        score += 1
        print(f"Score: {score}")
        enemyX = random.randint(0, 736)
        enemyY = random.randint(50, 150)

    # -------------------------------
    # Draw everything
    # -------------------------------
    player(playerX, playerY)
    enemy(enemyX, enemyY)

    # Update screen
    pygame.display.update()
