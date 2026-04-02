#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
TTT-06
Tic-Tac-Toe Game created with
    * Not 9 variables anymore
    * simple printing
    * using functions
    * using main
    * using conditionals
    * using loops
    * using containers
    * using File I/O and "AI"
    * with MODULES
    * NO Graphics


    # File dependencies:

        ttt-06.py --------> engine_module.py ------> display_module.py
                    \
                     \----> fileio_module.py

Created on Sun Nov  3 11:54:40 2024

@author: pfrank
"""

import engine_module
import fileio_module

def main():
    """
    Runs the GAME SEQUENCE, calling the sequence of functions to run the game

    Returns
    -------
    None.

    """

    # READ high scores
    # ---------------
    scores_file = "TTT_high_scores.txt"
    # first use of a module function
    high_scores = fileio_module.read_high_scores(scores_file)


    # Run Game until user selects quit
    while True:

        # TOP MENU
        # ---------------
        # top menu runs inside the engine module until it returns
        op, player_info = engine_module.run_top_menu_loop(high_scores)

        # Get user selection
        # ---------------
        mode = 1 # default game mode. 1) PvP (default)), 2) PvC
        if op == "quit":
            break # exits menu loop
        else:
            if op.isdigit():
                mode = int(op)


        # Run Game
        # ---------------
        high_scores = engine_module.run_game_loop(mode, player_info, high_scores)


    # WRITE high scores
    # ---------------
    fileio_module.write_high_scores(scores_file, high_scores)

    print("The End")


if __name__ == "__main__":
    main()
