class SmartDevice:
    name = ""
    location = ""
    is_on = False
    def __init__(self,name, location):
        self.name = name
        self.location = location
        self.is_on = False
    def TurnOn(self):
        self.is_on = True
        print(f"{self.name} is at {self.location} is now ON")
    def TurnOff(self):
        self.is_on = False
        print(f"{self.name} at {self.location} is now OFF")
    def Get_status(self):
        if self.is_on == True:
            str = f"{self.name} at the {self.location} is now ON"
        else:
            str = f"{self.name} at the {self.location} is now OFF"
        return str

light_kitchen = SmartDevice("kitchen_lights","kitchen")
bedroom_fan = SmartDevice("bedroom_fan","bedroom")
status = light_kitchen.Get_status()
print(status)
light_kitchen.TurnOn()
status1 = bedroom_fan.Get_status()
print(status1)
    