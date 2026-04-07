# Assignment: Blackjack GUI Project Phase 3
# Class: DEV 128
# Date: 06/19/2025
# Author: Jonah Martinez
# Description: Blackjack game implementation using Card, Deck, and Hand classes.

#!/usr/bin/env python3
# Presentation tier of the Blackjack game
# Implement playerCanPlayTurn method and play, hit and stand event handlers

import tkinter as tk
from tkinter import ttk

from jonah_martinez_blackjack import Blackjack

from jonah_martinez_objects import Card, Hand, Deck

STARTING_BALANCE = 100


class BlackjackFrame(ttk.Frame):
    def __init__(self, parent):
        ttk.Frame.__init__(self, parent, padding="10 10 10 10")
        self.parent = parent

        # Define string variables for text entry fields
        self.money = tk.StringVar()
        self.bet = tk.StringVar()
        self.dealerCards = tk.StringVar()
        self.dealerPoints = tk.StringVar()
        self.playerCards = tk.StringVar()
        self.playerPoints = tk.StringVar()
        self.result = tk.StringVar()

        # Initialize game variables
        self.game = Blackjack(STARTING_BALANCE)
        self.gameOver = True

        # Inititalize components
        self.initComponents()

        # Display current money amount
        self.money.set("$" + str(self.game.money))

        # Initialize bet to 0
        self.bet.set("0")

    def initComponents(self):
        self.pack()

        # Display the grid of labels and text entry fields
        ttk.Label(self, text="Money:").grid(column=0, row=0, sticky=tk.E)
        ttk.Entry(self, width=25, textvariable=self.money, state="readonly").grid(
            column=1, row=0, sticky=tk.W
        )

        ttk.Label(self, text="Bet:").grid(column=0, row=1, sticky=tk.E)
        ttk.Entry(self, width=25, textvariable=self.bet).grid(
            column=1, row=1, sticky=tk.W
        )

        ttk.Label(self, text="DEALER").grid(column=0, row=2, sticky=tk.E)

        ttk.Label(self, text="Cards:").grid(column=0, row=3, sticky=tk.E)
        ttk.Entry(self, width=50, textvariable=self.dealerCards, state="readonly").grid(
            column=1, row=3, sticky=tk.W
        )

        ttk.Label(self, text="Points:").grid(column=0, row=4, sticky=tk.E)
        ttk.Entry(
            self, width=25, textvariable=self.dealerPoints, state="readonly"
        ).grid(column=1, row=4, sticky=tk.W)

        ttk.Label(self, text="YOU").grid(column=0, row=5, sticky=tk.E)

        ttk.Label(self, text="Cards:").grid(column=0, row=6, sticky=tk.E)
        ttk.Entry(self, width=50, textvariable=self.playerCards, state="readonly").grid(
            column=1, row=6, sticky=tk.W
        )

        ttk.Label(self, text="Points:").grid(column=0, row=7, sticky=tk.E)
        ttk.Entry(
            self, width=25, textvariable=self.playerPoints, state="readonly"
        ).grid(column=1, row=7, sticky=tk.W)

        self.makeButtons1()

        ttk.Label(self, text="RESULT:").grid(column=0, row=9, sticky=tk.E)
        ttk.Entry(self, width=50, textvariable=self.result, state="readonly").grid(
            column=1, row=9, sticky=tk.W
        )

        self.makeButtons2()

        for child in self.winfo_children():
            child.grid_configure(padx=5, pady=3)

    def makeButtons1(self):
        # Create a frame to store the two buttons
        buttonFrame = ttk.Frame(self)

        # Add the button frame to the bottom row of the main grid
        buttonFrame.grid(column=1, row=8, sticky=tk.W)

        # Add two buttons to the button frame
        ttk.Button(buttonFrame, text="Hit", command=self.hit).grid(column=0, row=0)
        ttk.Button(buttonFrame, text="Stand", command=self.stand).grid(column=1, row=0)

    def makeButtons2(self):
        # Create a frame to store the two buttons
        buttonFrame = ttk.Frame(self)

        # Add the button frame to the bottom row of the main grid
        buttonFrame.grid(column=1, row=10, sticky=tk.W)

        # Add two buttons to the button frame
        ttk.Button(buttonFrame, text="Play", command=self.play).grid(column=0, row=0)
        ttk.Button(buttonFrame, text="Exit", command=self.exit).grid(column=1, row=0)

    def displayDealer(self):
        """Method to update the dealer hand and the dealer points in the GUI"""
        self.dealerCards.set(str(self.game.dealerHand.shortDisplay()))
        self.dealerPoints.set(str(self.game.dealerHand.points))

    def displayPlayer(self):
        """Method to update the player hand and the dealer points in the GUI"""
        self.playerCards.set(str(self.game.playerHand.shortDisplay()))
        self.playerPoints.set(str(self.game.playerHand.points))

    def displayResult(self):
        """Method to update the result of the game
        Calls determineOutcome to decide what the outcome of the game is.
        Updates the result and the money
        """
        outcome = self.game.determineOutcome()
        self.result.set(outcome)
        self.money.set("$" + str(self.game.money))  # Update money display
        self.bet.set(0)  # Reset bet to 0

    def playerCanPlayTurn(self):
        """Method confirms that the game is underway and sets result to blank,
        and returns True indicating that player can play a turn (i.e. can
        select hit or stand)
        otherwise if game in not underway, updates result with correct
        feedback, and returns False
        """
        if not self.gameOver:
            self.result.set("")
            return True
        else:
            self.result.set("Game is not underway. Please start a new game.")
            return False

    def hit(self):
        """Method to implement user selecting to hit.
        Method confirms that user can play a turn, if not returns
        else calls the takePlayerTurn and reports the player state by calling displayPlayer.
        Next checks if player is busted, if so ends the game and updates the result by
        calling displayResult.
        """
        if not self.playerCanPlayTurn():
            return

        # Call the takePlayerTurn method to deal a card to the player
        self.game.takePlayerTurn()

        # Display the updated player hand and points
        self.displayPlayer()

        # Check if the player is busted
        if self.game.playerHand.isBusted:
            self.gameOver = True
            self.displayResult()

    def stand(self):
        """Method to implement user selecting to stand.
        Method confirms that user can play a turn, if not returns
        else ends the game and has the dealer play his turn and
        reports the dealer state by calling displayDealer.
        Finally updates the result by calling displayResult."""
        if not self.playerCanPlayTurn():
            return
        # End the game and let the dealer play his turn
        self.gameOver = True
        self.game.takeDealerTurn()
        # Display the dealer's hand and points
        self.displayDealer()
        # Display the result of the game
        self.displayResult()

    def play(self):
        """Method to start a new game.
        Method checks that the game is not already underway,
            if so gives feedback in results and returns
        Else
            First reads the bet amount and verifies that it is valid. If not valid,
                gives feedback by updating the result textEntry and returns
            Next starts the game by updating gameover, setting the bet on the game,
                calling setupRound and displaying player's & dealer's card and points
            It should also check for a blackjack and take needed actions.
        """
        # Check if game is already underway
        if not self.gameOver:
            self.result.set("Game is already underway.")
            return  # Read and validate bet amount using getBet method
        try:
            bet_value = int(self.bet.get())
        except ValueError:
            self.result.set("Invalid bet amount. Please enter a valid number.")
            return

        # Use the game's getBet method to validate and set the bet
        bet_result = self.game.getBet(bet_value)
        if isinstance(bet_result, str):  # getBet returned an error message
            self.result.set(bet_result)
            return
        else:
            self.result.set("")  # Clear previous result message

        # Start the game
        self.gameOver = False
        self.game.setupRound()

        # Display dealer and player cards and points
        self.displayDealer()
        self.displayPlayer()

        # Check for blackjack
        player_has_blackjack = (
            self.game.playerHand.points == 21 and len(self.game.playerHand) == 2
        )

        if player_has_blackjack:
            # End the game and determine outcome
            self.gameOver = True
            self.displayResult()

    def exit(self):
        self.parent.destroy()


if __name__ == "__main__":
    root = tk.Tk()
    root.title("Blackjack")
    BlackjackFrame(root)
    root.mainloop()
