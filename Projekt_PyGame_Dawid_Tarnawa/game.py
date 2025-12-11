import pygame
import sys
import math
import random
from entities import Player, Enemy, Enemy_3
from potions import Potion
from game_screens import GameOverScreen
from config import SCREEN_WIDTH, SCREEN_HEIGHT, BLACK, BROWN, DARK_BROWN, WHITE

#Pętla gry
def game_loop(screen, assets):
    player = Player(450, 600, max_hp=300, animations=assets['player_anim'], dead_animations=assets['player_dead_anim'])
    bullets = []
    enemies = []
    potions = []

    score = 0
    score_font = pygame.font.SysFont("arial", 30)

    screen_center_x = SCREEN_WIDTH // 2
    screen_center_y = SCREEN_HEIGHT // 2

    base_bullet_speed = 10
    bullet_speed = base_bullet_speed
    shoot_cooldown = 300
    last_shot_time = 0
    bullet_anim_speed = 50

    base_damage = 10
    damage = base_damage

    enemy_spawn_distance = 600
    enemy_spawn_interval = 6000
    last_enemy_spawn_time = 0

    speed_boost_active = False
    speed_boost_end_time = 0

    damage_boost_active = False
    damage_boost_end_time = 0

    clock = pygame.time.Clock()
    run = True

    while run:
        dt = clock.tick(60)
        current_time = pygame.time.get_ticks()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                run = False

        keys = pygame.key.get_pressed()
        player.update(keys, current_time)

        if current_time - last_enemy_spawn_time > enemy_spawn_interval:
            last_enemy_spawn_time = current_time
            for _ in range(random.randint(1, 3)):
                angle = random.uniform(0, 2 * math.pi)
                ex = player.x + math.cos(angle) * enemy_spawn_distance
                ey = player.y + math.sin(angle) * enemy_spawn_distance
                enemy_type = random.choice(["e1", "e2", "e3"])
                if enemy_type == "e1":
                    enemy = Enemy(ex, ey, 100, assets['enemy_image'])
                elif enemy_type == "e2":
                    enemy = Enemy(ex, ey, 80, assets['enemy_image_2'], speed=3)
                else:
                    enemy = Enemy_3(ex, ey, assets['enemy_image_3'])
                enemies.append(enemy)

        for enemy in enemies:
            if enemy.hp > 0:
                enemy.move_towards(player.x, player.y, 150)
                if enemy.can_shoot(current_time) and math.hypot(enemy.x - player.x, enemy.y - player.y) <= 500:
                    bullets.append(enemy.shoot(player.x, player.y, current_time, bullet_speed=7))

        if pygame.mouse.get_pressed()[0] and current_time - last_shot_time > shoot_cooldown and player.hp > 0:
            player.animating = True
            player.anim_index = 0
            player.last_anim_time = current_time

            mx, my = pygame.mouse.get_pos()
            angle = math.atan2(my - screen_center_y, mx - screen_center_x)
            dx = math.cos(angle) * bullet_speed
            dy = math.sin(angle) * bullet_speed

            bullets.append({
                "x": player.x + assets['player_anim'][0].get_width() // 2,
                "y": player.y + assets['player_anim'][0].get_height() // 2,
                "dx": dx, "dy": dy,
                "frame_index": 0,
                "last_anim_time": current_time,
                "from_enemy": False,
                "enemy_arrow": False
            })
            last_shot_time = current_time

        camera_x = player.x - screen_center_x
        camera_y = player.y - screen_center_y

        for x in range(-1, 2):
            for y in range(-1, 2):
                screen.blit(assets['background'], ((x * assets['bg_width']) - (camera_x % assets['bg_width']), (y * assets['bg_height']) - (camera_y % assets['bg_height'])))

        for enemy in enemies:
            if enemy.hp > 0:
                enemy.draw(screen, camera_x, camera_y)

        for potion in potions:
            potion.draw(screen, camera_x, camera_y)

        for bullet in bullets[:]:
            bullet["x"] += bullet["dx"]
            bullet["y"] += bullet["dy"]
            if bullet.get("from_enemy", False) and bullet.get("enemy_arrow", False):
                bullet_rect = assets['enemy_arrow_img'].get_rect(topleft=(bullet["x"] - camera_x, bullet["y"] - camera_y))
            else:
                bullet_rect = assets['bullet_frames'][0].get_rect(topleft=(bullet["x"] - camera_x, bullet["y"] - camera_y))

            if not bullet["from_enemy"]:
                for enemy in enemies:
                    if enemy.hp > 0:
                        enemy_rect = enemy.image.get_rect(topleft=(enemy.x - camera_x, enemy.y - camera_y))
                        if enemy_rect.colliderect(bullet_rect):
                            enemy.hp -= int(damage)
                            if enemy.hp <= 0:
                                if isinstance(enemy, Enemy_3):
                                    score += 500
                                elif enemy.speed == 3:
                                    score += 100
                                else:
                                    score += 200
                                drop_chance = random.random()
                                if drop_chance < 0.1:
                                    potions.append(Potion(enemy.x, enemy.y, assets['potion1_image'], effect_type='speed', duration=5000))
                                elif drop_chance < 0.2:
                                    potions.append(Potion(enemy.x, enemy.y, assets['potion2_image'], effect_type='damage', duration=5000))
                                elif drop_chance < 0.3:
                                    potions.append(Potion(enemy.x, enemy.y, assets['potion3_image'], effect_type='heal', duration=0, value=60))
                            bullets.remove(bullet)
                            break

            if bullet["from_enemy"]:
                player_rect = assets['player_anim'][0].get_rect(center=(screen_center_x, screen_center_y))
                if player_rect.colliderect(bullet_rect) and player.hp > 0:
                    player.hp -= 10
                    bullets.remove(bullet)
                    continue

            if bullet["from_enemy"] and bullet.get("enemy_arrow", False):
                screen.blit(assets['enemy_arrow_img'], (bullet["x"] - camera_x, bullet["y"] - camera_y))
            else:
                if current_time - bullet["last_anim_time"] > bullet_anim_speed:
                    bullet["frame_index"] = (bullet["frame_index"] + 1) % len(assets['bullet_frames'])
                    bullet["last_anim_time"] = current_time
                screen.blit(assets['bullet_frames'][bullet["frame_index"]], (bullet["x"] - camera_x, bullet["y"] - camera_y))

        player_rect = assets['player_anim'][0].get_rect(center=(screen_center_x, screen_center_y))
        for potion in potions[:]:
            potion_rect = potion.get_rect(camera_x, camera_y)
            if player_rect.colliderect(potion_rect):
                if potion.effect_type == 'speed':
                    player.speed = 8
                    speed_boost_active = True
                    speed_boost_end_time = current_time + potion.duration
                elif potion.effect_type == 'damage':
                    damage = base_damage * 1.5
                    damage_boost_active = True
                    damage_boost_end_time = current_time + potion.duration
                elif potion.effect_type == 'heal':
                    player.hp = min(player.hp + potion.value, player.max_hp)
                potions.remove(potion)

        if speed_boost_active and current_time > speed_boost_end_time:
            player.speed = 4
            speed_boost_active = False

        if damage_boost_active and current_time > damage_boost_end_time:
            damage = base_damage
            damage_boost_active = False

        player.draw(screen, screen_center_x, screen_center_y)

        score_text = f"Wynik: {score}"
        score_surface = score_font.render(score_text, True, WHITE)

        padding = 10
        score_rect = score_surface.get_rect()
        frame_rect = pygame.Rect(
            SCREEN_WIDTH - score_rect.width - 2 * padding - 20,
            20,
            score_rect.width + 2 * padding,
            score_rect.height + 2 * padding
        )
        pygame.draw.rect(screen, DARK_BROWN, frame_rect)
        inner_rect = frame_rect.inflate(-4, -4)
        pygame.draw.rect(screen, BROWN, inner_rect)
        text_rect = score_surface.get_rect(center=inner_rect.center)
        screen.blit(score_surface, text_rect)

        if player.hp <= 0:
            if player.dead_anim_index < len(assets['player_dead_anim']) - 1:
                pygame.display.flip()
                continue
            else:
                try:
                    with open("score.txt", "a") as f:
                        f.write(f"{score}\n")
                except Exception as e:
                    print("Błąd zapisu wyniku:", e)
                GameOverScreen(screen, score, assets['background_1']).run()
                return

        pygame.display.flip()