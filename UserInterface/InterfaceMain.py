import pygame
from UserInterface import UserInterface
import sys
sys.path.insert(1, 'RaspberryPiCode\SensorIntergration')
from Sensors import FakeSensor

pygame.init()

userInterface: UserInterface = UserInterface()

CarbonDioxideSensor = FakeSensor("Co2 Sensor")
CarbonMonoxideSensor = FakeSensor("Co Sensor")
CarbonDioxideSensor.StartSensor()
CarbonMonoxideSensor.StartSensor()


def main(userInterface: UserInterface):

    clock = pygame.time.Clock()
    run = True
    while run:
        clock.tick(userInterface.getFPS())
        eventList = userInterface.eventListener.getKeyEvents()
        for event in eventList:
            if event.type == pygame.QUIT:
                run = False
        
        userInterface.buttonHandler.HandleEvents(eventList)
        userInterface.DrawWindow()

        CarbonDioxideSensor.Tick(1)
        CarbonMonoxideSensor.Tick(1)


    pygame.quit()
    


main(userInterface)