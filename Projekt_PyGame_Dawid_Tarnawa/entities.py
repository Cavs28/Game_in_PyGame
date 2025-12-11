import pygame
import math
from config import GREEN, GREY, BLACK

#Entity
class Entity:
    def __init__(self, x, y, max_hp):
        self.x = x
        self.y = y
        self.max_hp = max_hp
        self.hp = max_hp

    def draw_hp_bar(self, surface, center_x, center_y, width=100, height=10):
        hp_bar_x = center_x - width // 2
        hp_bar_y = center_y + 50
        pygame.draw.rect(surface, GREY, (hp_bar_x, hp_bar_y, width, height))
        fill_width = int(width * (self.hp / self.max_hp))
        pygame.draw.rect(surface, GREEN, (hp_bar_x, hp_bar_y, fill_width, height))
        pygame.draw.rect(surface, BLACK, (hp_bar_x, hp_bar_y, width, height), 2)

# Klasa gracza
class Player(Entity):
    def __init__(self, x, y, max_hp, animations, dead_animations):
        super().__init__(x, y, max_hp)
        self.animations = animations
        self.dead_animations = dead_animations
        self.anim_index = 0
        self.animating = False
        self.last_anim_time = 0
        self.animation_speed = 100
        self.speed = 4
        self.dead_animating = False
        self.dead_anim_index = 0
        self.dead_anim_start_time = 0
        self.dead_anim_speed = 120

    def update(self, keys, current_time):
        if self.hp > 0:
            if keys[pygame.K_w]:
                self.y -= self.speed
            if keys[pygame.K_s]:
                self.y += self.speed
            if keys[pygame.K_a]:
                self.x -= self.speed
            if keys[pygame.K_d]:
                self.x += self.speed

            if self.animating and current_time - self.last_anim_time > self.animation_speed:
                self.anim_index += 1
                self.last_anim_time = current_time
                if self.anim_index >= len(self.animations):
                    self.animating = False
                    self.anim_index = 0
        else:
            if not self.dead_animating:
                self.dead_animating = True
                self.dead_anim_index = 0
                self.last_anim_time = current_time
            if self.dead_animating and current_time - self.last_anim_time > self.dead_anim_speed:
                self.dead_anim_index += 1
                self.last_anim_time = current_time
                if self.dead_anim_index >= len(self.dead_animations):
                    self.dead_anim_index = len(self.dead_animations) - 1

    def draw(self, surface, center_x, center_y):
        if self.hp > 0:
            frame = self.animations[self.anim_index] if self.animating else self.animations[0]
        else:
            frame = self.dead_animations[self.dead_anim_index]
        rect = frame.get_rect(center=(center_x, center_y))
        surface.blit(frame, rect)
        if self.hp > 0:
            self.draw_hp_bar(surface, rect.centerx - 8, rect.bottom - 50)

#Klasa wroga (pierwszego rodzaju)
class Enemy(Entity):
    def __init__(self, x, y, max_hp, image, speed=2, shoot_cooldown=2000):
        super().__init__(x, y, max_hp)
        self.image = image
        self.speed = speed
        self.shoot_cooldown = shoot_cooldown
        self.last_shot_time = 0

    def move_towards(self, target_x, target_y, stop_distance):
        dx = target_x - self.x
        dy = target_y - self.y
        dist = math.hypot(dx, dy)
        if dist > stop_distance:
            self.x += self.speed * dx / dist
            self.y += self.speed * dy / dist

    def can_shoot(self, current_time):
        return current_time - self.last_shot_time > self.shoot_cooldown

    def shoot(self, target_x, target_y, current_time, bullet_speed):
        dx = target_x - self.x
        dy = target_y - self.y
        dist = math.hypot(dx, dy) or 1
        vx = bullet_speed * dx / dist
        vy = bullet_speed * dy / dist
        self.last_shot_time = current_time
        return {"x": self.x + self.image.get_width() // 2, "y": self.y + self.image.get_height() // 2,
                "dx": vx, "dy": vy, "frame_index": 0, "last_anim_time": current_time, "from_enemy": True, "enemy_arrow": True}

    def draw(self, surface, camera_x, camera_y):
        screen_x = self.x - camera_x
        screen_y = self.y - camera_y
        surface.blit(self.image, (screen_x, screen_y))
        self.draw_hp_bar(surface, screen_x + self.image.get_width() // 2, screen_y + self.image.get_height() // 2)

#Klasa wroga drugiego rodzaju
class Enemy_3(Enemy):
    def __init__(self, x, y, image):
        super().__init__(x, y, max_hp=150, image=image, speed=1, shoot_cooldown=1000)