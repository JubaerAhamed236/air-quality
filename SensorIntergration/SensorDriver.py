import RaspberryPiCode.SensorIntergration.Sensors as Sensors
sensor_list : list[Sensors.FakeSensor] = list()

def AppendSensor(sensor: Sensors.FakeSensor):
    sensor_list.append(sensor)

def TickAll(x):
    for sensor in sensor_list:
        sensor.Tick(x)