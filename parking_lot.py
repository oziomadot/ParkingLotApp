from vehicle import Car, Motorcycle
from electric_vehicle import ElectricCar, ElectricBike

class ParkingLot:
    def __init__(self, capacity, ev_capacity, level):
        self.capacity = capacity
        self.ev_capacity = ev_capacity
        self.level = level
        self.slots = [None] * capacity
        self.ev_slots = [None] * ev_capacity

    def _getEmptySlot(self, slots):
        for i, s in enumerate(slots):
            if s is None:
                return i
        return -1

    def park(self, regnum, make, model, color, is_ev=False, is_bike=False):
        if is_ev:
            slot_id = self._getEmptySlot(self.ev_slots)
            if slot_id == -1:
                return -1
            vehicle = ElectricBike(regnum, make, model, color) if is_bike else ElectricCar(regnum, make, model, color)
            self.ev_slots[slot_id] = vehicle
        else:
            slot_id = self._getEmptySlot(self.slots)
            if slot_id == -1:
                return -1
            vehicle = Motorcycle(regnum, make, model, color) if is_bike else Car(regnum, make, model, color)
            self.slots[slot_id] = vehicle
        return slot_id + 1

    def leave(self, slot_id, is_ev=False):
        slots = self.ev_slots if is_ev else self.slots
        if 0 <= slot_id - 1 < len(slots) and slots[slot_id - 1] is not None:
            slots[slot_id - 1] = None
            return True
        return False

    def status(self):
        """Print current status and return stats"""
        all_slots = [(i + 1, v) for i, v in enumerate(self.slots + self.ev_slots) if v]

        print("Slot | Type | RegNum | Make | Model | Color")
        for slot_id, v in all_slots:
            print(f"{slot_id} | {v.getType()} | {v.getRegNum()} | {v.getMake()} | {v.getModel()} | {v.getColor()}")

        normal_occupied = sum(1 for s in self.slots if s is not None)
        ev_occupied = sum(1 for s in self.ev_slots if s is not None)
        return {
            "Normal": f"{normal_occupied}/{self.capacity}",
            "EV": f"{ev_occupied}/{self.ev_capacity}",
        }

if __name__ == "__main__":
    lot = ParkingLot(capacity=3, ev_capacity=2, level=1)
    lot.park("ABC123", "Toyota", "Camry", "Blue", is_ev=False)
    lot.park("EV001", "Tesla", "Model 3", "White", is_ev=True)

    print("\n--- Parking Lot Status ---")
    lot.status()
