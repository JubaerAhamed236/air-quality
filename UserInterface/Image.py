import pygame

class Image():

    def __init__(self, pos: tuple[int], image_path: str):
        self.image = pygame.image.load(image_path)
        self.image_pos = pos

    def getImage(self):
        return self.image

    def setImage(self, image_path: str):
        self.image = pygame.image.load(image_path)

    def getImagePos(self):
        return self.image_pos

    def setImagePos(self, pos: tuple[int]):
        self.image_pos = pos