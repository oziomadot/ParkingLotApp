from vehicle import Vehicle

class ElectricVehicle(Vehicle):
    def __init__(self, regnum, make, model, color, charge=0):
        super().__init__(regnum, make, model, color)
        self.charge = charge

    def setCharge(self, charge):
        self.charge = charge

    def getCharge(self):
        return self.charge


class ElectricCar(ElectricVehicle):
    def getType(self): return "Electric Car"


class ElectricBike(ElectricVehicle):
    def getType(self): return "Electric Bike"
