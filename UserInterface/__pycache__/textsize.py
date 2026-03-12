import pygame

class Menu():

    def __init__(self):

        self.visible = False
        self.rect = pygame.Rect(200,120,200,150)

        # TEXT SIZE
        self.font_size = 30
        self.font = pygame.font.SysFont(None, self.font_size)
