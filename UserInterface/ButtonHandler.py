import pygame
from EventHandler import MouseEvent
from Text import DisplayText, StatText


class Button():

    def __init__(self, posX: int, posY: int, width: int, hight: int,colour: pygame.Color, text: str, text_colour):

        self.rect = pygame.rect.Rect(posX, posY, width, hight)
        self.pressed = False
        self.action = 0
        self.colour = colour
        self.text = DisplayText((posX,posY), text, text_colour)
        self.visable = True
        
    

    def PressButton(self):
        self.pressed = True

    def UnpressButton(self):
        self.pressed = False

    def getPressed(self):
        return self.pressed

    def getAction(self):
        return self.action

    def setAction(self, action: int):
        self.action = action

    def getRect(self):
        return self.rect

    def getColour(self):
        return self.colour

    def setColour(self, colour: pygame.Color):
        self.colour = colour

    def getText(self):
        return self.text

    def setText(self, text: str):
        self.text = text

    def ReciveMouseEvent(self, event: MouseEvent):
        if self.isInsideRect(event.getPos):
            self.PressButton()

    def isInsideRect(self, posX,posY):
        
        if posX > self.rect.left and posX < self.rect.right and posY > self.rect.top and posY < self.rect.bottom:
            return True

    def ButtonFuntion(self):
        print("Button pressed!")


class ButtonHandler():

    def __init__(self):
        self.button_list: list[Button] = list()

    def getButtonList(self):
        return self.button_list

    def AddButton(self, new_button: Button):
        self.button_list.append(new_button)

    def HandleEvents(self, event_list):
        for button in self.button_list:

            if button.visable:

                for event in event_list:

                    if event.type == pygame.MOUSEBUTTONDOWN and button.isInsideRect(event.posX,event.posY):

                        button.PressButton()
                        button.ButtonFuntion()

                    if event.type == pygame.MOUSEBUTTONUP:

                        button.UnpressButton()
                




    
