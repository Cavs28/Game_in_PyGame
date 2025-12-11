import pygame
import sys
from ui_elements import InfoButton
from config import SCREEN_WIDTH, SCREEN_HEIGHT, FONT_NAME, FONT_ADUMU, BLACK, DARK_GREEN, WHITE, YELLOW, RED, DARK_BROWN, BROWN

#Klasa Menu
class Menu:
    def __init__(self, screen, options, background_image, help_background_image):
        self.screen = screen
        self.font = pygame.font.SysFont(FONT_ADUMU, 60)
        self.options = options
        self.selected = 0
        self.option_rects = []
        self.background = background_image
        self.info_button = InfoButton()
        self.help_background = help_background_image

    def draw(self):
        self.screen.blit(self.background, (0, 0))

        self.option_rects = []
        mouse_pos = pygame.mouse.get_pos()

        for i, option in enumerate(self.options):
            text_color = BLACK
            text = self.font.render(option, True, text_color)
            rect = text.get_rect(center=(self.screen.get_width() // 2, 320 + i * 100))

            if rect.collidepoint(mouse_pos):
                text_color = DARK_GREEN
                self.selected = i
                text = self.font.render(option, True, text_color)

            self.screen.blit(text, rect)
            self.option_rects.append(rect)

        highlight = self.info_button.collidepoint(mouse_pos)
        self.info_button.draw(self.screen, highlight)
        pygame.display.flip()

    def run(self):
        running = True
        while running:
            self.draw()
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_UP:
                        self.selected = (self.selected - 1) % len(self.options)
                    elif event.key == pygame.K_DOWN:
                        self.selected = (self.selected + 1) % len(self.options)
                    elif event.key == pygame.K_RETURN:
                        return self.options[self.selected].lower()
                elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                    mx, my = pygame.mouse.get_pos()
                    if self.info_button.collidepoint((mx, my)):
                        HelpScreen(self.screen, self.help_background).run()
                    else:
                        for i, rect in enumerate(self.option_rects):
                            if rect.collidepoint(mx, my):
                                return self.options[i].lower()
#Klasa dla obrazu po klinięciu i
class HelpScreen:
    def __init__(self, screen, background_image):
        self.screen = screen
        self.background = background_image
        self.font_title = pygame.font.SysFont(FONT_NAME, 56, bold=True)
        self.font_body = pygame.font.SysFont(FONT_NAME, 34)
        self.font_back = pygame.font.SysFont(FONT_NAME, 30)
        self.back_text = "Wróć do menu"
        self.back_rect = None

        self.controls = [
            ("WSAD", "–    poruszanie postacią"),
            ("Mysz (lewy)", "–    atak/kierunek strzału"),
            ("ESC", "–    wyjście do menu z gry"),
            ("Zbieranie mikstur", "–    wejdź w ikonkę mikstury"),
        ]

    def draw(self, highlight_back=False):
        self.screen.blit(self.background, (0, 0))
        title = self.font_title.render("Sterowanie:", True, BLACK)
        title_rect = title.get_rect(center=(self.screen.get_width() // 2, 120))
        self.screen.blit(title, title_rect)

        y = 220
        for label, desc in self.controls:
            label_surf = self.font_body.render(label, True, DARK_GREEN)
            self.screen.blit(label_surf, (80, y))
            if desc:
                desc_surf = self.font_body.render(desc, True, DARK_GREEN)
                self.screen.blit(desc_surf, (320, y))
            y += 50

        color = YELLOW if highlight_back else WHITE
        back_surface = self.font_back.render(self.back_text, True, color)
        self.back_rect = back_surface.get_rect(topleft=(15, 15))
        self.screen.blit(back_surface, self.back_rect)
        pygame.display.flip()

    def run(self):
        clock = pygame.time.Clock()
        while True:
            mouse_pos = pygame.mouse.get_pos()
            highlight_back = self.back_rect and self.back_rect.collidepoint(mouse_pos)
            self.draw(highlight_back=highlight_back)
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                elif event.type == pygame.KEYDOWN:
                    if event.key in [pygame.K_ESCAPE, pygame.K_RETURN]:
                        return
                elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                    if self.back_rect and self.back_rect.collidepoint(event.pos):
                        return
            clock.tick(60)

#Klasa ekranu po przegranej
class GameOverScreen:
    def __init__(self, screen, score, background_image):
        self.screen = screen
        self.score = score
        self.background = background_image
        self.font_title = pygame.font.SysFont(FONT_NAME, 80, bold=True)
        self.font_score = pygame.font.SysFont(FONT_NAME, 50, bold=True)
        self.font_info = pygame.font.SysFont(FONT_NAME, 36)
        self.font_rank = pygame.font.SysFont(FONT_NAME, 42)
        self.font_back = pygame.font.SysFont(FONT_NAME, 30)
        self.rank, self.best_scores = self.get_rank_and_scores()
        self.back_text = "Wróć do menu"
        self.back_rect = None

    def get_rank_and_scores(self):
        try:
            with open("score.txt", "r") as f:
                scores = f.readlines()
            scores = [int(s.strip()) for s in scores if s.strip().isdigit()]
            scores.sort(reverse=True)
        except FileNotFoundError:
            scores = []
        rank = None
        for i, s in enumerate(scores):
            if s == self.score:
                rank = i + 1
                break
        best_scores = scores[:5]
        return rank, best_scores

    def draw(self, highlight_back=False):
        self.screen.blit(self.background, (0, 0))
        title = self.font_title.render("GAME OVER", True, RED)
        title_rect = title.get_rect(center=(self.screen.get_width() // 2, 120))
        self.screen.blit(title, title_rect)

        score_text = self.font_score.render(f"Twój wynik to: {self.score}", True, BLACK)
        score_rect = score_text.get_rect(center=(self.screen.get_width() // 2, 240))
        self.screen.blit(score_text, score_rect)

        if self.rank is not None and self.rank <= 3:
            place_text = self.font_rank.render(f"Jesteś {self.rank}. w najlepszych wynikach!", True, BLACK)
        else:
            place_text = self.font_rank.render("Nie jesteś w najlepszych wynikach.", True, BLACK)
        place_rect = place_text.get_rect(center=(self.screen.get_width() // 2, 320))
        self.screen.blit(place_text, place_rect)

        best_label = self.font_info.render("Najlepsze wyniki:", True, BLACK)
        best_label_rect = best_label.get_rect(center=(self.screen.get_width() // 2, 410))
        self.screen.blit(best_label, best_label_rect)
        for i, s in enumerate(self.best_scores):
            best_score_text = self.font_info.render(f"{i+1}. {s}", True, BLACK)
            best_score_rect = best_score_text.get_rect(center=(self.screen.get_width() // 2, 450 + i * 36))
            self.screen.blit(best_score_text, best_score_rect)

        color = YELLOW if highlight_back else WHITE
        back_surface = self.font_back.render(self.back_text, True, color)
        self.back_rect = back_surface.get_rect(topleft=(15, 15))
        self.screen.blit(back_surface, self.back_rect)

        pygame.display.flip()

    def run(self):
        clock = pygame.time.Clock()
        while True:
            mouse_pos = pygame.mouse.get_pos()
            highlight_back = self.back_rect and self.back_rect.collidepoint(mouse_pos)
            self.draw(highlight_back=highlight_back)
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                elif event.type == pygame.KEYDOWN:
                    if event.key in [pygame.K_ESCAPE, pygame.K_RETURN]:
                        return
                elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                    if self.back_rect and self.back_rect.collidepoint(event.pos):
                        return
            clock.tick(60)

#Funkcja do pokazania najlepszych wyników
def show_best_score(screen, background_image):
    font_title = pygame.font.SysFont(FONT_NAME, 40, bold=True)
    font_scores = pygame.font.SysFont(FONT_NAME, 50)
    font_back = pygame.font.SysFont(FONT_NAME, 30)

    try:
        with open("score.txt", "r") as f:
            scores = f.readlines()
        scores = [int(s.strip()) for s in scores if s.strip().isdigit()]
        scores.sort(reverse=True)
        top_scores = scores[:5]
    except FileNotFoundError:
        top_scores = []

    back_text = "Wróć do menu"
    back_surface = font_back.render(back_text, True, BLACK)
    back_rect = back_surface.get_rect(topleft=(10, 10))

    running = True
    while running:
        screen.blit(background_image, (0, 0))

        title_text = font_title.render("Najlepsze wyniki", True, BLACK)
        title_rect = title_text.get_rect(center=(SCREEN_WIDTH // 2, 150))
        screen.blit(title_text, title_rect)

        for i, score in enumerate(top_scores):
            score_text = font_scores.render(f"{i + 1}. {score}", True, BLACK)
            score_rect = score_text.get_rect(center=(SCREEN_WIDTH // 2, 250 + i * 60))
            screen.blit(score_text, score_rect)

        if not top_scores:
            no_score_text = font_scores.render("Brak wyników", True, WHITE)
            no_score_rect = no_score_text.get_rect(center=(SCREEN_WIDTH // 2, 230))
            screen.blit(no_score_text, no_score_rect)

        mouse_pos = pygame.mouse.get_pos()
        color = YELLOW if back_rect.collidepoint(mouse_pos) else WHITE
        back_surface = font_back.render(back_text, True, color)
        screen.blit(back_surface, back_rect)

        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN or event.key == pygame.K_ESCAPE:
                    running = False
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if back_rect.collidepoint(event.pos):
                    running = False