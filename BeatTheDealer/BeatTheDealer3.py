#BeatTheDealer

"""
This program will have a player insert a given wager amount. They will then roll
two dice and be given a total. They will then be prompted to roll again or stand.
The goal for the user is to get as close to 21 without going over. The dealer will
then go and if they roll higher than the player without going over the player loses.
If the player wins they will be given back their wager plus the value of the wager.
If they lose they will lose their wager. If it is a tie their wager will be 
returned to them.
"""

import random

def roll_dice():
    die1 = random.randrange(1,7)
    die2 = random.randrange(1,7)
    print(f"You rolled: {die1} and {die2}")
    return die1 + die2

def roll_dice_dealer():
    die3 = random.randrange(1,7)
    die4 = random.randrange(1,7)
    print(f"Dealer rolled: {die3} and {die4}")
    return die3 + die4

player_move = "Y"

starting_balance = 100
balance = 0

while player_move == "Y":
    wager = 0
    total = 0
    dealer_total = 0
    dealer_start = 0
    
    print("\nWELCOME TO BEAT THE DEALER!") 
    print(f"Starting balance: ${starting_balance}")
    
    wager = float(input("\nEnter your wager: "))
    
    if wager > starting_balance:
        print("\n*Your wager was greater than your balance*")
    if wager <= 0:
        print("\n*Your wager must be greater than $0*")
    if wager > 0:
        if wager <= starting_balance: 
            print("\nYour turn!")
            total = roll_dice()
            print(f"Your total: {total}")
            player_move = input("Roll again or stay?  (R/S): ")
            player_move = player_move.upper()
            
            while player_move == "R":
                total += roll_dice()
                print(f"Your total: {total}")
                if total > 21:                              #Player busts
                    print(f"BUST! You lose ${wager}.")
                    balance = starting_balance - wager
                    print(f"Your balance: ${balance}")
                    player_move = input("\nPlay another round? (Y/N)")
                    player_move = player_move.upper()
                    if balance <= 0:
                        print("\nLooks like you're all out of money!")
                        player_move = "SNAP"
                if total <= 21:
                    player_move = input("Roll again or stay?  (R/S): ")
                player_move = player_move.upper()
                    
                    
                    
                    
            if player_move == "S":    #Player's total is saved as "total"
                print("Dealer's turn!")
                while dealer_total < 17:
                    dealer_total += roll_dice_dealer()
                    print(f"Dealer total: {dealer_total}")
                        
                if dealer_total > 21:           #Dealer busting
                    print("The Dealer busted. You win!")
                    balance = starting_balance + wager
                    print(f"Your balance: ${balance}")
                    player_move = input("\nPlay another round? (Y/N)")
                    player_move = player_move.upper()
                if dealer_total >= 17:          #Dealer not busting
                    if dealer_total <= 21:
                          
                        if dealer_total > total:
                            print(f"You lose ${wager}.")
                            balance = starting_balance - wager
                            print(f"Your balance: ${balance}")
                            player_move = input("\nPlay another round? (Y/N)")
                            player_move = player_move.upper()
                            if balance <= 0:
                                print("\nLooks like you're all out of money!")
                                player_move = "SNAP"
                        if total > dealer_total:
                            print(f"\nYou won ${wager}!")
                            balance = starting_balance + wager
                            print(f"Your balance: ${balance}")
                            player_move = input("\nPlay another round? (Y/N)")
                            player_move = player_move.upper()
                        if total == dealer_total:
                            print(f"\nIt's a tie!\nYour balance: ${starting_balance}")
                            player_move = input("\nPlay another round? (Y/N)")
                            player_move = player_move.upper()
                            if balance <= 0:
                                print("\nLooks like you're all out of money!")
                                player_move = "SNAP"
            starting_balance = balance
    
if player_move == "N":                    
    print("\nGAMER OVER!",f"\nFinal balance: ${balance}","\nThanks for playing!")

if player_move == "SNAP":
    print("\nBetter luck next time!")