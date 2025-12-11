import pygame

#Klasa dla potionów
class Potion:
    def __init__(self, x, y, image, effect_type='speed', duration=5000, value=0):
        self.x = x
        self.y = y
        self.image = image
        self.effect_type = effect_type
        self.duration = duration
        self.value = value

    def draw(self, surface, camera_x, camera_y):
        surface.blit(self.image, (self.x - camera_x, self.y - camera_y))

    def get_rect(self, camera_x, camera_y):
        return self.image.get_rect(topleft=(self.x - camera_x, self.y - camera_y))