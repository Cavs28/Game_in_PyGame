import pygame
import sys
from config import SCREEN_WIDTH, SCREEN_HEIGHT
from assets import load_assets
from game_screens import Menu, show_best_score
from game import game_loop

#Główna funkcja gry
def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("Realm of the Mad God")

    assets = load_assets()

    main_menu = Menu(
        screen,
        ["Graj", "Najlepszy wynik", "Wyjdz"],
        assets['background_menu'],
        assets['background_1']
    )

    while True:
        choice = main_menu.run()
        if choice == "graj":
            game_loop(screen, assets)
        elif choice == "najlepszy wynik":
            show_best_score(screen, assets['background_1'])
        elif choice == "wyjdz":
            pygame.quit()
            sys.exit()

if __name__ == "__main__":
    main()