import pygame
from EventHandler import EventListener
from ButtonHandler import ButtonHandler, Button
from Menu import Menu
from Text import DisplayText , Text
from Image import Image


class UserInterface():

    def __init__(self):

        self.FPS = 60
        self.Width, self.Hight = 1280, 720
        self.Window = pygame.display.set_mode((self.Width, self.Hight))
        self.font = pygame.font.SysFont('LucidiaSansRegular', 45)

        pygame.display.set_caption("Air Quality Sensor")

        self.text_list: list[Text] = list()

        #TODO not perminent
        self.temp_text = DisplayText((200,400),"Menu",(0,0,0))
        self.text_list.append(self.temp_text)
        # end of todo

        self.eventListener = EventListener()

        self.buttonHandler = ButtonHandler()

        self.testButton1 = Button(100,200,100,50,(255,0,0),"button",(0,0,255))
        self.testButton2 = Button(300,200,100,50,(255,125,0),"button",(0,255,0))
        self.testButton3 = Button(500,200,100,50,(255,255,0),"button",(0,0,0))
        self.testButton4 = Button(700,200,100,50,(0,255,0),"button",(255,125,0))
        self.testButton5 = Button(900,200,100,50,(0,0,255),"button",(255,0,0))

        

        self.buttonHandler.AddButton(self.testButton1)
        self.buttonHandler.AddButton(self.testButton2)
        self.buttonHandler.AddButton(self.testButton3)
        self.buttonHandler.AddButton(self.testButton4)
        self.buttonHandler.AddButton(self.testButton5)

        self.myMenu = Menu()

        self.test_image1 = Image((600, 400), r"RaspberryPiCode\UserInterface\ImageFiles\test_image.png")
        self.image_list: list[Image] = list()
        self.image_list.append(self.test_image1)

    def getFPS(self):
        return self.FPS

    def setFPS(self, fps: int):
        self.FPS = fps

    def getWidth(self):
        return self.Width


    def getHight(self):
        return self.Hight

    def getWindow(self):
        return self.Window

    def getFont(self):
        return self.font

    def setFont(self, font):
        self.font = font

    def getTextList(self):
        return self.text_list

    def getEventListener(self):
        return self.eventListener

    def getButtonHandler(self):
        return self.buttonHandler

    def getMyMenu(self):
        return self.myMenu

    def getImageList(self):
        return self.image_list

    def DrawImages(self, image_list: list[Image]):
        for image in image_list:
            self.Window.blit(image.getImage(), image.getImagePos())

    def DrawWindow(self):
        self.Window.fill((0, 0, 0))

        self.Window.blit(self.font.render("Air Quality Sensor", True, (255, 255, 255)), (0, 0))

        self.myMenu.openMenu()
        self.myMenu.draw(self.Window)
        self.DrawButtons(self.buttonHandler.getButtonList())
        self.DrawImages(self.image_list)
        pygame.display.flip()
    

    def DrawButtons(self, button_list: list[Button]):

        rect_list: (list[pygame.Rect]) = list()
        colour_list: (list[pygame.Color]) = list()

        for button in button_list:
            if button.visable:
                rect_list.append(button.rect)
                colour_list.append(button.colour)
                self.text_list.append(button.text)

        self.DrawRects(rect_list, colour_list)
        self.DrawTexts(self.text_list)


    def DrawMenus(self):
        pass


    def DrawRects(self, rect_list: list[pygame.Rect], colour_list: list[pygame.Rect]):

        for i in range(0, len(rect_list)):
            pygame.draw.rect(self.Window, colour_list[i], rect_list[i])

    def DrawTexts(self, text_list: list[Text]):

        for text in text_list:
            self.Window.blit(self.font.render(text.getTextString(), True, text.getColour()), text.getTextPos())