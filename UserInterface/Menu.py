import pygame

class Menu():

    def __init__(self):
        self.visible = False
        self.rect = pygame.Rect(200,400,200,150)

    def getVisible(self):
        return self.visible

    def getRect(self):
        return self.rect

    def setRect(self, rect: pygame.Rect):
        self.rect = rect

    def openMenu(self):
        self.visible = True

    def closeMenu(self):
        self.visible = False

    def draw(self, screen):
        if self.visible:
            pygame.draw.rect(screen, (255,255,255), self.rect)