import pygame
from abc import ABC, abstractmethod

class EventListener():

    def __init__(self):
        self.new_event = Event(0)
        self.event_list = list()
        self.mouse_status = False

    def getNewEvent(self):
        return self.new_event

    def getEventList(self):
        return self.event_list

    def getMouseStatus(self):
        return self.mouse_status

    def setMouseStatus(self, status: bool):
        self.mouse_status = status

    def getKeyEvents(self):
        self.event_list.clear()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.new_event = WindowEvent(event.type)
                self.event_list.append(self.new_event)
            if event.type == pygame.MOUSEBUTTONDOWN or self.mouse_status:
                self.new_event = MouseEvent(event.type, True, pygame.mouse.get_pos())
                self.event_list.append(self.new_event)
            if event.type == pygame.MOUSEBUTTONUP:
                self.new_event = MouseEvent(event.type, False, pygame.mouse.get_pos())
                self.event_list.append(self.new_event)  

        return self.event_list              


class Event(ABC):

    def __init__(self, type):
        self.type = type

    def getType(self):
        return self.type


class MouseEvent(Event):

    def __init__(self, type, mouse_state, mousePos):
        super(MouseEvent, self).__init__(type)
        self.mouse_state = mouse_state
        self.posX = mousePos[0]
        self.posY = mousePos[1]

    def getMouseState(self):
        return self.mouse_state

    def setMouseState(self, state: bool):
        self.mouse_state = state

    def getPosX(self):
        return self.posX

    def getPosY(self):
        return self.posY

    def getPos(self):
        return (self.posX, self.posY)


class WindowEvent(Event):

    def __init__(self, type):
        super(WindowEvent, self).__init__(type)


class MenuEvent(Event):

    def __init__(self, type):
        super(MenuEvent, self).__init__(type)