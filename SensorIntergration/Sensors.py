import random
from abc import ABC, abstractmethod

class Sensor(ABC):

    def __init__(self,name):
        self.name = name
        self.running = False
        self.reading = 800

    def Tick(self):
        pass

    def DataRequest(self):
        print("data requested from " + self.name)
        print(self.reading)
        return self.reading

    def StartSensor(self):
        self.running = True
        print(self.name + " has started.")

    def StopSensor(self):
        self.running = False
        print(self.name + " has started.")

    def DataSteam(self):
        pass 

class FakeSensor(Sensor):
    
    

    def __init__(self, name):

        self.name = name
        self.running = False
        self.reading = 800
        self.realistic_max = 1200
        self.realistic_min = 300
        self.change_weight = random.randint(1,10)

    def Tick(self, x):
        while x > 0:
            if self.running:
                if self.reading < self.realistic_min or self.reading > self.realistic_max or random.randint(1,10) == 1:
                    self.change_weight = random.randint(-10,10)

                if self.reading < 200:
                    self.change_weight = random.randint(1,10)

                self.reading = self.reading + (random.randint(1,5) * self.change_weight)
                print(self.name + " ppm" + str(self.reading))
            else:
                print(self.name + " is not running")
            x -= 1

    

    def DataSteam(self):
        pass

    class PiSensor(Sensor):


        pass

