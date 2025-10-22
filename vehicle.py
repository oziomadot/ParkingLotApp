class Vehicle:
    def __init__(self, regnum, make, model, color):
        self.regnum = regnum
        self.make = make
        self.model = model
        self.color = color

    def getMake(self): return self.make
    def getModel(self): return self.model
    def getColor(self): return self.color
    def getRegNum(self): return self.regnum
    def getType(self): return "Generic Vehicle"


class Car(Vehicle):
    def getType(self): return "Car"


class Motorcycle(Vehicle):
    def getType(self): return "Motorcycle"


class Truck(Vehicle):
    def getType(self): return "Truck"


class Bus(Vehicle):
    def getType(self): return "Bus"
