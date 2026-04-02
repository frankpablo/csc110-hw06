#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
DISPLAY module

Has all the input-output functions for the console.

Created on Sun Nov  3 11:56:56 2024

@author: pfrank
"""

def print_board(grid, turn_count):
    """ Prints the 3 by 3 board (3 prints, 3 variables per line) """
    print("Board:")
    for i in range( len(grid) ):
        for j in range( len(grid[0]) ): #assumes square grid with >0 elements
            if turn_count == 0:
                # (3*i + j) converts grid index to linear number
                print(f" {(3*i + j + 1):3d} ", end="")
            else:
                print(f" {grid[i][j]:3s} ", end="")
            if j < 2:
                print("|", end="")
        print() # new line to go to next line
        if i < 2:
            print("-----|-----|-----")
    print()



def get_input(turn):
    """
    Get user input for either player, casts it to an integer, and returns it

    First, we use a conditional to check te turn,
        is to format the prompt

    Then, it runs a loop to make sure the input is correct.
        It gets the input  from the user and converts it to int,
        If it is all digits and in the correct interval, it ends the loop
        Otherwise, it prints a warning and lets the loop continue

    Parameters
    ----------
    turn : integer
        1 for player 1; 2 for player 2.

    Returns
    -------
    user_input : int
        a number in the range [1,9].

    """
    if turn == 1:
        user_symbol = "X"
    else:
        user_symbol = "O"

    # Checker loop. Will not let you pick a bad number ------------------------
    # This loop stops when the function returns from inside the loop
    while True:
        # get user input and cast it to an integer IF it is all digits
        str_input= input(f"Player {turn} ({user_symbol}): give me a number 1 to 9: ")
        if str_input.isdigit():
            user_input = int( str_input )
            if (1<= user_input<= 9):
                # Here, we can simply return the value to stop the loop
                return user_input
        print("Please try again (a number beetween 1 and 9 ONLY)")
    # Checker loop END --------------------------------------------------------


def show_high_scores(high_scores):
    """ Very basic high-scores printer """
    print("\nHigh Scores")
    print(20*"-")
    for key in high_scores.keys():
        print(f"{key} : {high_scores[key]}")
    print()



def show_diff_menu_loop():
    """ Menu to get the difficulty level """

    while True:
        diff_menu =  ("Difficulty\n"
                     "-------------------------\n"
                     "1) Easy\n"
                     "2) Intermediate\n"
                     "3) Hard\n"
                     "4) Quit\n"
                     )
        print(diff_menu)
        op = input("Difficulty: (single digit please)? ")
        if op not in ["1","2","3","4"]:
            print("Please pick from within the options!")
            continue
        elif op == "4":
            print ("Quitting. Bye-Bye!")
            return -1 # flag value to quit program
        else:
            difficulty = int(op)
            print()
            return difficulty


def get_user_score(name, high_scores):
    """ gets a player record from the high_scores or creates a new one """
    score = high_scores.get(name, -1)
    if score == -1:
        print (f"There is no High-score for {name}")
        return [name, 0]
    else:
        print (f"The High-score for {name} is {score}")

    return [name, score]



def show_top_menu_loop(high_scores):
    """
    Runs the top menu to obtain game state info

    The information returned includes the option picked,
    and the player information (names and scores)

    Parameters
    ----------
    high_scores : dictionary
        Name:score key:value pairs.

    Returns
    -------
    string
        option selected for gameplay.
    list with two pairs
        list with two (string, int) tuples for:
        [(player1_name, player1_record), (player2_name, player2_record)]

    """
    while True:
        top_menu =  ("TIC TAC TOE Model Project\n"
                     "-------------------------\n"
                     "1) Player1(X) vs Player2(O)\n"
                     "2) Player1(X) vs Computer(O)\n"
                     "3) Show High-Scores\n"
                     "4) Quit\n"
                     )
        print (top_menu)
        op = input ("Choose an option [1,2,3,or 4]: ")
        if op not in ["1","2","3","4"]:
            continue
        if op == "4":
            print ("Quitting. Bye-Bye!")
            player_info = []
            return "quit", player_info
        if op == "3":
            show_high_scores(high_scores)
            continue

        print()

        # read input: name for player 1 (Always needed for modes 1 and 2)
        while True:
            player1_name = input("Player 1: What's your name (single word please)? ")
            if " " not in player1_name and player1_name.isalpha():
                break
            print ("Please add no spaces, numbers or symbols")

        print()

        # get player1_record
        player1_record = get_user_score(player1_name, high_scores)

        if op == "1":
            # read input: name for player 2
            while True:
                player2_name = input("Player 2: What's your name (single word please)? ")
                if " " not in player2_name and player2_name.isalpha():
                    break
                print ("Please add no spaces, numbers or symbols")

        if op == "2":

            player2_name = "Computer"

            # get difficulty
            difficulty = show_diff_menu_loop()

            # example of how to read a flag value for "quitting"
            if difficulty == -1:
                op = "quit"


        # read file: history of wins vs losses per player
        # get player1_record
        player2_record = get_user_score(player2_name, high_scores)

        player_info = [(player1_name, player1_record), (player2_name, player2_record)]
        # Exit the top menu
        return op, player_info
