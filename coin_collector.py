import pygame
import sys

# --- Initialization ---
pygame.init()
screen = pygame.display.set_mode((800, 500))
pygame.display.set_caption("Coin Collector")
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 36)

FLOOR_Y = 450

# --- Assets (with fallbacks) ---
try:
    sprite_right = pygame.image.load("hero_right.png").convert_alpha()
    sprite_left  = pygame.image.load("hero_left.png").convert_alpha()
except:
    sprite_right = pygame.Surface((30, 40))
    sprite_right.fill((0, 100, 255))
    sprite_left = sprite_right.copy()

def reset_game():
    hero_rect = pygame.Rect(50, FLOOR_Y - 40, 30, 40)
    vel_y = 0
    on_ground = False
    facing_right = True
    coins = [
        [140, 320, False], [340, 250, False], [540, 300, False],
        [690, 200, False], [350, 420, False], [200, 420, False],
    ]
    return hero_rect, vel_y, on_ground, facing_right, coins

# --- Initial State ---
hero_rect, vel_y, on_ground, facing_right, coins = reset_game()

platforms = [
    pygame.Rect(100, 350, 120, 15),
    pygame.Rect(300, 280, 120, 15),
    pygame.Rect(500, 330, 120, 15),
    pygame.Rect(650, 230, 100, 15),
]

won = False

# --- Main Loop ---
while True:
    clock.tick(60)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    keys = pygame.key.get_pressed()

    if not won:
        # 1. Movement
        if keys[pygame.K_LEFT]:
            hero_rect.x -= 4
            facing_right = False
        if keys[pygame.K_RIGHT]:
            hero_rect.x += 4
            facing_right = True

        # 2. Jumping
        if keys[pygame.K_SPACE] and on_ground:
            vel_y = -13
            on_ground = False

        # 3. Gravity & Physics
        vel_y += 0.6
        hero_rect.y += int(vel_y)
        
        # Keep player on screen
        hero_rect.x = max(0, min(hero_rect.x, 800 - hero_rect.width))

        # 4. Collision: Ground
        on_ground = False
        if hero_rect.bottom >= FLOOR_Y:
            hero_rect.bottom = FLOOR_Y
            vel_y = 0
            on_ground = True

        # 5. Collision: Platforms
        for plat in platforms:
            if hero_rect.colliderect(plat) and vel_y >= 0:
                if hero_rect.bottom <= plat.top + 10:
                    hero_rect.bottom = plat.top
                    vel_y = 0
                    on_ground = True

        # 6. Collision: Coins
        for coin in coins:
            if not coin[2]:
                if hero_rect.collidepoint(coin[0], coin[1]):
                    coin[2] = True

        if all(c[2] for c in coins):
            won = True

    # --- Drawing ---
    screen.fill((135, 206, 235)) # Sky
    
    # Ground
    pygame.draw.rect(screen, (34, 139, 34), (0, FLOOR_Y, 800, 50)) 
    
    # Platforms
    for plat in platforms:
        pygame.draw.rect(screen, (100, 60, 30), plat)
        
    # Coins
    for coin in coins:
        if not coin[2]:
            pygame.draw.circle(screen, (255, 215, 0), (coin[0], coin[1]), 10)

    # Hero
    current_sprite = sprite_right if facing_right else sprite_left
    screen.blit(current_sprite, hero_rect.topleft)

    # UI
    collected = sum(1 for c in coins if c[2])
    screen.blit(font.render(f"Coins: {collected}/{len(coins)}", True, (0,0,0)), (10, 10))

    if won:
        win_text = font.render("YOU WIN!", True, (0, 100, 0))
        screen.blit(win_text, (350, 220))

    pygame.display.flip()