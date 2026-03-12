import pygame
from abc import ABC, abstractmethod

class Text(ABC):

    def __init__(self, pos: tuple[int], display_text: str, colour: pygame.Color):
        self.text_string = display_text
        self.text_pos = pos
        self.colour = colour

    def getTextString(self):
        return self.text_string

    def setTextString(self, text: str):
        self.text_string = text

    def getTextPos(self):
        return self.text_pos

    def setTextPos(self, pos: tuple[int]):
        self.text_pos = pos

    def getColour(self):
        return self.colour

    def setColour(self, colour: pygame.Color):
        self.colour = colour
        self.font = "LucidiaSansRegular"



class DisplayText(Text):
    

    def __init__(self, pos: tuple[int], display_text: str, colour: pygame.Color):
        super(DisplayText, self).__init__(pos, display_text, colour)


class StatText(Text):

    def __init__(self, pos: tuple[int], display_text: int, colour: pygame.Color):
        display_text = str(display_text)
        super(DisplayText, self).__init__(pos, display_text, colour)
