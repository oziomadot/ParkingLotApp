import tkinter as tk


class ParkingView:
    """Encapsulates Tkinter widgets and layout for the parking app.

    The view exposes simple methods for reading form values and appending
    text to the log area. Handlers are registered by the controller.
    """

    def __init__(self, root=None):
        self.root = root or tk.Tk()
        self.root.geometry("650x850")
        self.root.resizable(0, 0)
        self.root.title("Parking Lot Manager")

        # input values
        self.num_value = tk.StringVar()
        self.ev_value = tk.StringVar()
        self.make_value = tk.StringVar()
        self.model_value = tk.StringVar()
        self.color_value = tk.StringVar()
        self.reg_value = tk.StringVar()
        self.level_value = tk.StringVar()
        self.ev_car_value = tk.IntVar()
        self.ev_car2_value = tk.IntVar()
        self.slot1_value = tk.StringVar()
        self.slot2_value = tk.StringVar()
        self.reg1_value = tk.StringVar()
        self.slot_value = tk.StringVar()
        self.ev_motor_value = tk.IntVar()

        self._build()

    def _build(self):
        tfield = tk.Text(self.root, width=70, height=15)
        self.tfield = tfield

        label_head = tk.Label(self.root, text='Parking Lot Manager', font='Arial 14 bold')
        label_head.grid(row=0, column=0, padx=10, columnspan=4)

        label_head = tk.Label(self.root, text='Lot Creation', font='Arial 12 bold')
        label_head.grid(row=1, column=0, padx=10, columnspan=4)

        lbl_num = tk.Label(self.root, text='Number of Regular Spaces', font='Arial 12')
        lbl_num.grid(row=2, column=0, padx=5)

        num_entry = tk.Entry(self.root, textvariable=self.num_value, width=6, font='Arial 12')
        num_entry.grid(row=2, column=1, padx=4, pady=2)

        lbl_ev = tk.Label(self.root, text='Number of EV Spaces', font='Arial 12')
        lbl_ev.grid(row=2, column=2, padx=5)

        ev_entry = tk.Entry(self.root, textvariable=self.ev_value, width=6, font='Arial 12')
        ev_entry.grid(row=2, column=3, padx=4, pady=4)

        lbl_level = tk.Label(self.root, text='Floor Level', font='Arial 12')
        lbl_level.grid(row=3, column=0, padx=5)

        level_entry = tk.Entry(self.root, textvariable=self.level_value, width=6, font='Arial 12')
        level_entry.grid(row=3, column=1, padx=4, pady=4)
        level_entry.insert(tk.INSERT, "1")

        self.create_btn = tk.Button(self.root, text="Create Parking Lot", font="Arial 12",
                                    bg='lightblue', fg='black', activebackground="teal", padx=5, pady=5)
        self.create_btn.grid(row=4, column=0, padx=4, pady=4)

        label_car = tk.Label(self.root, text='Car Management', font='Arial 12 bold')
        label_car.grid(row=5, column=0, padx=10, columnspan=4)

        lbl_make = tk.Label(self.root, text='Make', font='Arial 12')
        lbl_make.grid(row=6, column=0, padx=5)

        make_entry = tk.Entry(self.root, textvariable=self.make_value, width=12, font='Arial 12')
        make_entry.grid(row=6, column=1, padx=4, pady=4)

        lbl_model = tk.Label(self.root, text='Model', font='Arial 12')
        lbl_model.grid(row=6, column=2, padx=5)

        model_entry = tk.Entry(self.root, textvariable=self.model_value, width=12, font='Arial 12')
        model_entry.grid(row=6, column=3, padx=4, pady=4)

        lbl_color = tk.Label(self.root, text='Color', font='Arial 12')
        lbl_color.grid(row=7, column=0, padx=5)

        color_entry = tk.Entry(self.root, textvariable=self.color_value, width=12, font='Arial 12')
        color_entry.grid(row=7, column=1, padx=4, pady=4)

        lbl_reg = tk.Label(self.root, text='Registration #', font='Arial 12')
        lbl_reg.grid(row=7, column=2, padx=5)

        reg_entry = tk.Entry(self.root, textvariable=self.reg_value, width=12, font='Arial 12')
        reg_entry.grid(row=7, column=3, padx=4, pady=4)

        evToggle = tk.Checkbutton(self.root, text='Electric', variable=self.ev_car_value, onvalue=1, offvalue=0, font='Arial 12')
        evToggle.grid(column=0, row=8, padx=4, pady=4)

        motorToggle = tk.Checkbutton(self.root, text='Motorcycle', variable=self.ev_motor_value, onvalue=1, offvalue=0, font='Arial 12')
        motorToggle.grid(column=1, row=8, padx=4, pady=4)

        self.park_btn = tk.Button(self.root, text="Park Car", font="Arial 11",
                                  bg='lightblue', fg='black', activebackground="teal", padx=5, pady=5)
        self.park_btn.grid(column=0, row=9, padx=4, pady=4)

        lbl_slot = tk.Label(self.root, text='Slot #', font='Arial 12')
        lbl_slot.grid(row=10, column=0, padx=5)

        slot_entry = tk.Entry(self.root, textvariable=self.slot_value, width=12, font='Arial 12')
        slot_entry.grid(row=10, column=1, padx=4, pady=4)

        evToggleRemove = tk.Checkbutton(self.root, text='Remove EV?', variable=self.ev_car2_value, onvalue=1, offvalue=0, font='Arial 12')
        evToggleRemove.grid(column=2, row=10, padx=4, pady=4)

        self.remove_btn = tk.Button(self.root, text="Remove Car", font="Arial 11",
                                    bg='lightblue', fg='black', activebackground="teal", padx=5, pady=5)
        self.remove_btn.grid(column=0, row=11, padx=4, pady=4)

        spacer1 = tk.Label(self.root, text="")
        spacer1.grid(row=12, column=0)

        self.slotreg_btn = tk.Button(self.root, text="Get Slot ID by Registration #", font="Arial 11",
                                     bg='lightblue', fg='black', activebackground="teal", padx=5, pady=5)
        self.slotreg_btn.grid(column=0, row=13, padx=4, pady=4)

        slot1_entry = tk.Entry(self.root, textvariable=self.slot1_value, width=12, font='Arial 12')
        slot1_entry.grid(row=13, column=1, padx=4, pady=4)

        self.slotcolor_btn = tk.Button(self.root, text="Get Slot ID by Color", font="Arial 11",
                                       bg='lightblue', fg='black', activebackground="teal", padx=5, pady=5)
        self.slotcolor_btn.grid(column=2, row=13, padx=4, pady=4)

        slot2_entry = tk.Entry(self.root, textvariable=self.slot2_value, width=12, font='Arial 12')
        slot2_entry.grid(row=13, column=3, padx=4, pady=4)

        self.regcolor_btn = tk.Button(self.root, text="Get Registration # by Color", font="Arial 11",
                                      bg='lightblue', fg='black', activebackground="teal", padx=5, pady=5)
        self.regcolor_btn.grid(column=0, row=14, padx=4, pady=4)

        reg1_entry = tk.Entry(self.root, textvariable=self.reg1_value, width=12, font='Arial 12')
        reg1_entry.grid(row=14, column=1, padx=4, pady=4)

        self.charge_btn = tk.Button(self.root, text="EV Charge Status", font="Arial 11",
                                    bg='lightblue', fg='black', activebackground="teal", padx=5, pady=5)
        self.charge_btn.grid(column=2, row=14, padx=4, pady=4)

        self.status_btn = tk.Button(self.root, text="Current Lot Status", font="Arial 11",
                                    bg='PaleGreen1', fg='black', activebackground="PaleGreen3", padx=5, pady=5)
        self.status_btn.grid(column=0, row=15, padx=4, pady=4)

        tfield.grid(column=0, row=16, padx=10, pady=10, columnspan=4)

    # small API for controller
    def append_log(self, text: str):
        self.tfield.insert(tk.END, text)

    def clear_log(self):
        self.tfield.delete('1.0', tk.END)

    def start(self):
        self.root.mainloop()
