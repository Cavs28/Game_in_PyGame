import pygame
from config import SCREEN_WIDTH, SCREEN_HEIGHT

#Funkcja load_assets ładująca wszystkie img
def load_assets():
    assets = {}

    # Tła
    assets['background'] = pygame.image.load("images/background.jpg").convert()
    assets['background'] = pygame.transform.scale(assets['background'], (4166, 4166))
    assets['bg_width'], assets['bg_height'] = assets['background'].get_size()

    assets['background_1'] = pygame.image.load("images/background_1.jpg").convert()
    assets['background_1'] = pygame.transform.scale(assets['background_1'], (SCREEN_WIDTH, SCREEN_HEIGHT))

    assets['background_menu'] = pygame.image.load("images/background menu.png").convert()
    assets['background_menu'] = pygame.transform.scale(assets['background_menu'], (SCREEN_WIDTH, SCREEN_HEIGHT))

    # Animacje garcza
    assets['player_anim'] = [pygame.transform.scale(pygame.image.load(f"images/player {i}.png").convert_alpha(), (100, 100)) for i in range(1, 9)]
    assets['player_dead_anim'] = [
        pygame.transform.scale(pygame.image.load(f"images/dead ({i}).png").convert_alpha(), (100, 100))
        for i in range(1, 7)
    ]

    # Animacje strzały
    assets['bullet_frames'] = [pygame.transform.scale(pygame.image.load(f"images/axe ({i}).png").convert_alpha(), (50, 50)) for i in range(1, 9)]

    # Przeciwnicy
    assets['enemy_image'] = pygame.transform.scale(pygame.image.load("images/enemy_1.png").convert_alpha(), (80, 80))
    assets['enemy_image_2'] = pygame.transform.scale(pygame.image.load("images/enemy_2.png").convert_alpha(), (80, 80))
    assets['enemy_image_3'] = pygame.transform.scale(pygame.image.load("images/enemy_3.png").convert_alpha(), (80, 80))

    # Potiony
    assets['potion1_image'] = pygame.transform.scale(pygame.image.load("images/potion_1.png").convert_alpha(), (60, 60)) # Speed
    assets['potion2_image'] = pygame.transform.scale(pygame.image.load("images/potion_2.png").convert_alpha(), (60, 60)) # Damage
    assets['potion3_image'] = pygame.transform.scale(pygame.image.load("images/potion_3.png").convert_alpha(), (60, 60)) # HP

    # Strzały przeciwników
    assets['enemy_arrow_img'] = pygame.transform.scale(pygame.image.load("images/arrow.png").convert_alpha(), (40, 40))

    return assets