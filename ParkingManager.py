import sys
import tkinter as tk

from gui.view import ParkingView
from gui.controller import ParkingController


"""Launcher that composes view and controller and starts the GUI."""


def main():
    view = ParkingView()
    controller = ParkingController(view)
    view.start()


if __name__ == '__main__':
    main()
