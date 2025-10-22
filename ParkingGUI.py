import tkinter as tk
from tkinter import messagebox
from parking_lot import ParkingLot

class ParkingApp:
    def __init__(self, root):
        self.root = root
        self.root.title("🚗 Parking Lot Manager")
        self.root.geometry("400x400")
        self.root.config(bg="#F8F8FF")

        # Create parking lot instance
        self.lot = ParkingLot(capacity=10, ev_capacity=3, level=1)

        # Title
        tk.Label(root, text="Parking Lot Management System", font=("Arial", 14, "bold"), bg="#F8F8FF").pack(pady=10)

        # Input fields
        tk.Label(root, text="Vehicle Plate:", bg="#F8F8FF").pack()
        self.plate_entry = tk.Entry(root)
        self.plate_entry.pack(pady=5)

        self.is_ev = tk.BooleanVar()
        tk.Checkbutton(root, text="Electric Vehicle (EV)", variable=self.is_ev, bg="#F8F8FF").pack()

        # Buttons
        tk.Button(root, text="Park Vehicle", command=self.park_vehicle, bg="#4CAF50", fg="white", width=20).pack(pady=5)
        tk.Button(root, text="Remove Vehicle", command=self.remove_vehicle, bg="#f44336", fg="white", width=20).pack(pady=5)
        tk.Button(root, text="View Status", command=self.show_status, bg="#2196F3", fg="white", width=20).pack(pady=5)

        # Status label
        self.status_label = tk.Label(root, text="", bg="#F8F8FF", font=("Arial", 11))
        self.status_label.pack(pady=10)

    def park_vehicle(self):
        plate = self.plate_entry.get().strip()
        if not plate:
            messagebox.showwarning("Input Error", "Please enter a vehicle plate.")
            return
        result = self.lot.park_vehicle(plate, self.is_ev.get())
        messagebox.showinfo("Result", result)
        self.update_status()

    def remove_vehicle(self):
        plate = self.plate_entry.get().strip()
        if not plate:
            messagebox.showwarning("Input Error", "Please enter a vehicle plate.")
            return
        result = self.lot.remove_vehicle(plate)
        messagebox.showinfo("Result", result)
        self.update_status()

    def show_status(self):
        stats = self.lot.status()
        messagebox.showinfo("Parking Status",
                            f"🚗 Normal: {stats['Normal']}\n⚡ EV: {stats['EV']}")
        self.update_status()

    def update_status(self):
        stats = self.lot.status()
        self.status_label.config(
            text=f"🚗 Normal: {stats['Normal']} | ⚡ EV: {stats['EV']}"
        )

if __name__ == "__main__":
    root = tk.Tk()
    app = ParkingApp(root)
    root.mainloop()
