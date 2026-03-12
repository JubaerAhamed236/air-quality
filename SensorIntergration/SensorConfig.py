from RaspberryPiCode.SensorIntergration.Sensors import FakeSensor
import RaspberryPiCode.SensorIntergration.SensorDriver as SensorDriver

#TODO make new class to save sensor data into a txt file

CarbonDioxideSensor = FakeSensor("Co2 Sensor")
CarbonMonoxideSensor = FakeSensor("Co Sensor")

CarbonDioxideSensor.StartSensor()


SensorDriver.AppendSensor(CarbonDioxideSensor)
SensorDriver.AppendSensor(CarbonMonoxideSensor)

SensorDriver.TickAll(1)
CarbonDioxideSensor.DataRequest()
SensorDriver.TickAll(1)
CarbonDioxideSensor.DataRequest()
SensorDriver.TickAll(1)
CarbonDioxideSensor.DataRequest()
SensorDriver.TickAll(1)
CarbonDioxideSensor.DataRequest()





