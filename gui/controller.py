import sys
import os

# Allow running this module directly for quick tests by adding the project
# root to sys.path when the package is executed as a script from the repo root.
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from parking_lot import ParkingLot
from vehicle import Vehicle
from electric_vehicle import ElectricVehicle


class ParkingController:
    """Connects ParkingLot model to the view handlers.

    The controller expects a `view` instance with the same API created in
    `gui.view.ParkingView`.
    """

    def __init__(self, view, parkinglot=None):
        self.view = view
        self.parkinglot = parkinglot or ParkingLot(capacity=20, ev_capacity=5, level=1)
        self._wire_handlers()

    def _wire_handlers(self):
        self.view.create_btn.config(command=self.create_lot)
        self.view.park_btn.config(command=self.park_car)
        self.view.remove_btn.config(command=self.remove_car)
        self.view.slotreg_btn.config(command=self.slot_by_reg)
        self.view.slotcolor_btn.config(command=self.slot_by_color)
        self.view.regcolor_btn.config(command=self.reg_by_color)
        self.view.charge_btn.config(command=self.charge_status)
        self.view.status_btn.config(command=self.show_status)

    def create_lot(self):
        # Detailed validation with clearer messages
        num_raw = self.view.num_value.get().strip()
        ev_raw = self.view.ev_value.get().strip()
        level_raw = self.view.level_value.get().strip()

        if not num_raw:
            self.view.append_log("Please enter the number of regular spaces.\n")
            return
        if not ev_raw:
            self.view.append_log("Please enter the number of EV spaces.\n")
            return
        if not level_raw:
            self.view.append_log("Please enter the floor level.\n")
            return

        try:
            num = int(num_raw)
        except ValueError:
            self.view.append_log(f"Invalid number for regular spaces: '{num_raw}'\n")
            return

        try:
            ev = int(ev_raw)
        except ValueError:
            self.view.append_log(f"Invalid number for EV spaces: '{ev_raw}'\n")
            return

        try:
            level = int(level_raw)
        except ValueError:
            self.view.append_log(f"Invalid floor level: '{level_raw}'\n")
            return

        # all good: create a new ParkingLot instance (ParkingLot has no
        # `create_parking_lot` method in the model)
        try:
            self.parkinglot = ParkingLot(num, ev, level)
            self.view.append_log(f"Created a parking lot with {num} regular slots and {ev} ev slots on level: {level}\n")
        except Exception as exc:
            msg = str(exc) or "Unable to create parking lot"
            self.view.append_log(msg + "\n")

    def park_car(self):
        reg = self.view.reg_value.get()
        make = self.view.make_value.get()
        model = self.view.model_value.get()
        color = self.view.color_value.get()
        is_ev = self.view.ev_car_value.get() == 1
        is_motor = self.view.ev_motor_value.get() == 1

        # instantiate proper vehicle type
        if is_ev:
            v = ElectricVehicle(reg, make, model, color)
        else:
            v = Vehicle(reg, make, model, color)

        res = self.parkinglot.park(reg, make, model, color, is_ev, is_motor)
        if res == -1:
            self.view.append_log("Sorry, parking lot is full\n")
        else:
            self.view.append_log(f"Allocated slot number: {res}\n")

    def remove_car(self):
        try:
            slot = int(self.view.slot_value.get())
            is_ev = self.view.ev_car2_value.get() == 1
            status = self.parkinglot.leave(slot, is_ev)
            if status:
                self.view.append_log(f"Slot number {slot} is free\n")
            else:
                self.view.append_log(f"Unable to remove a car from slot: {slot}\n")
        except Exception:
            self.view.append_log("Invalid slot id\n")

    def slot_by_reg(self):
        slotnum = self.parkinglot.find_slot_by_regnum(self.view.slot1_value.get())
        if slotnum >= 0:
            self.view.append_log(f"Identified slot: {slotnum}\n")
        else:
            self.view.append_log("Not found\n")

    def slot_by_color(self):
        regs = []
        ev_regs = []
        for i, s in enumerate(self.parkinglot.slots):
            if s is not None and s.color == self.view.slot2_value.get():
                regs.append(str(i+1))
        for i, s in enumerate(self.parkinglot.ev_slots):
            if s is not None and s.color == self.view.slot2_value.get():
                ev_regs.append(str(i+1))
        self.view.append_log("Identified slots: " + ', '.join(regs) + "\n")
        self.view.append_log("Identified slots (EV): " + ', '.join(ev_regs) + "\n")

    def reg_by_color(self):
        regnums = self.parkinglot.get_regnums_by_color(self.view.reg1_value.get())
        regnums_ev = self.parkinglot.get_ev_regnums_by_color(self.view.reg1_value.get())
        self.view.append_log("Registration Numbers: " + ', '.join(regnums) + "\n")
        self.view.append_log("Registration Numbers (EV): " + ', '.join(regnums_ev) + "\n")

    def charge_status(self):
        self.view.append_log("Electric Vehicle Charge Levels\nSlot\tFloor\tReg No.\tCharge %\n")
        for line in self.parkinglot.ev_status_lines():
            self.view.append_log(line + "\n")

    def show_status(self):
        self.view.append_log("Vehicles\nSlot\tFloor\tReg No.\tColor\tMake\tModel\n")
        for line in self.parkinglot.status_lines():
            self.view.append_log(line + "\n")
        self.view.append_log("\nElectric Vehicles\nSlot\tFloor\tReg No.\tColor\tMake\tModel\n")
        for line in self.parkinglot.ev_status_lines():
            self.view.append_log(line + "\n")
