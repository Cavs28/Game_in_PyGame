import pygame
from config import LIGHT_BLUE, YELLOW, WHITE

#Klasa InfoButton do przycisku i w MENU
class InfoButton:
    def __init__(self, pos=(40, 40), radius=22):
        self.pos = pos
        self.radius = radius
        self.font = pygame.font.SysFont("arial", int(radius * 1.3), bold=True)
        self.circle_color = LIGHT_BLUE
        self.text_color = WHITE

    def draw(self, surface, highlight=False):
        color = YELLOW if highlight else self.circle_color
        pygame.draw.circle(surface, color, self.pos, self.radius)
        text = self.font.render("i", True, self.text_color)
        text_rect = text.get_rect(center=self.pos)
        surface.blit(text, text_rect)

    def get_rect(self):
        return pygame.Rect(self.pos[0] - self.radius, self.pos[1] - self.radius, self.radius*2, self.radius*2)

    def collidepoint(self, point):
        x, y = point
        dx = x - self.pos[0]
        dy = y - self.pos[1]
        return dx*dx + dy*dy <= self.radius*self.radius