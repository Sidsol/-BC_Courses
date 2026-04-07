# Assignment: GUI Application for Speeding Fine Calculator
# Class: DEV 128
# Date: 06/16/2025
# Author: Jonah Martinez
# Description: This program implements a GUI application for calculating speeding fines in Funnyville.

import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
from speedingfine import SpeedingFineCalculator


# Class for the Presentation layer
class SpeedingFineFrame(ttk.Frame):
    def __init__(self, parent):

        ttk.Frame.__init__(self, parent, padding="10 10 10 10")
        # Business tier class
        self.speedingFineCalculator = SpeedingFineCalculator()

        # Save the parent so we can call destroy on the parent window
        self.parent = parent

        # Define variables for text entry fields
        self.speedLimit = tk.DoubleVar()
        self.clockedSpeed = tk.DoubleVar()
        self.speedingFine = tk.DoubleVar()

        self.initComponents()

    def initComponents(self):
        self.pack()
        self.initMainFrame()
        self.initButtonsFrame()

    def initMainFrame(self):
        # Add implementation:
        # Create a new Frame object and use grid method to add it to the parent frame (self).
        # Create and place the 6 labels and 3 text entry boxes.
        # Connect the DoubleVar attributes declared in the constructor to the text entry boxes.
        labelFrame = ttk.Frame(self)
        labelFrame.grid(row=0, column=0, columnspan=2, padx=5, pady=5)
        ttk.Label(labelFrame, text="Minimum Fine: $50").grid(
            row=0, column=0, columnspan=2, sticky=tk.W
        )
        ttk.Label(labelFrame, text="Penalty per MPH over the limit: $5").grid(
            row=1, column=0, sticky=tk.W
        )
        ttk.Label(labelFrame, text="Penalty per 50 MPH over the limit: $200").grid(
            row=2, column=0, sticky=tk.W
        )
        ttk.Label(labelFrame, text="Speed Limit:").grid(row=3, column=0, sticky=tk.W)
        ttk.Entry(labelFrame, textvariable=self.speedLimit).grid(
            row=3, column=1, sticky=tk.E
        )
        ttk.Label(labelFrame, text="Clocked Speed:").grid(row=4, column=0, sticky=tk.W)
        ttk.Entry(labelFrame, textvariable=self.clockedSpeed).grid(
            row=4, column=1, sticky=tk.E
        )
        ttk.Label(labelFrame, text="Speeding fine:").grid(row=5, column=0, sticky=tk.W)
        ttk.Entry(labelFrame, textvariable=self.speedingFine, state="readonly").grid(
            row=5, column=1, sticky=tk.E
        )

    def initButtonsFrame(self):
        # Add implementation:
        # Creates a new Frame object and use grid method to add it to the parent frame (self).
        # Create and place three buttons to this frame using grid method.
        # Add the corresponding event-handlers to the buttons.
        buttonFrame = ttk.Frame(self)
        buttonFrame.grid(row=6, column=0, columnspan=2, padx=5, pady=5)

        ttk.Button(buttonFrame, text="Calculate", command=self.calculateFine).grid(
            row=0, column=0, padx=5
        )
        ttk.Button(buttonFrame, text="Clear", command=self.clear).grid(
            row=0, column=1, padx=5
        )
        ttk.Button(buttonFrame, text="Exit", command=self.exit).grid(
            row=0, column=2, padx=5
        )

    def calculateFine(self):
        # Add implementation
        # Event-handler for the ‘Calculate’ button.
        # Read the values of Entry boxes corresponding to the speeding limit and clocked speed.
        # call the calculateSpeedingFine method on self.speedingFineCalculator object to calculate the fine,
        # populate the text entry box with the fine.
        self.speedingFineCalculator.speedingLimit = self.speedLimit.get()
        
        self.speedingFine.set(
            self.speedingFineCalculator.calculateSpeedingFine(self.clockedSpeed.get())
        )

    def clear(self):
        # Add implementation: clear all the text entry boxes
        self.speedLimit.set(0)
        self.clockedSpeed.set(0)
        self.speedingFine.set(0)

    def exit(self):
        self.parent.destroy()


def main():
    root = tk.Tk()
    root.title("Speeding Fine Calculator of Funnyville")
    SpeedingFineFrame(root)
    root.mainloop()


if __name__ == "__main__":
    main()
