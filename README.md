# **Homework Assignment 6**


**Due: On the Friday of lecture 27, by 8 PM**


# Objective

In this homework we are going to incorporate all f what we've done s far to:

1) Read data from a file
2) convert the list of strings read from the file into a dictionary
3) sort the dictionary
4) write the dictionary to file

## Before you code: UNDERSTAND the model Tic-Tac-Toe project

The TTT model project has been changing as we learn more things.
At this point, you will be working on the incomplete TTT-06 project,
which includes five files:

  * `ttt-06.py`, which is the start file for the whole project
  * `engine_module.py` which controls the game logic
  * `fileio_module.py` which has the functions that read and write data to files
  * `display_module.py` which contains any functions that deal with input form user or printouts to the terminal.
  * `TTT_high_scores.txt` which is the file that will be read and written to
  * `TTT_high_scores_ORIGINAL.txt`, which is the required start point for your work. **This file should NEVER be opened or modified.**

## Before you code: A PLAN

You will be asked to fill out two functions (`read_high_scores` and `write_high_scores`) in the fileio module and to add a small amount of code to the end of a function (`run_game_loop`) in the engine module.

Before you do this, you should plan how to accomplish what you intend to do using comments.

Then, you should sanity-check your plan by running multiple scenarios through your logic.

Only once the plan works should you start coding. And once you start, you should always test that:

  1) the code compiles, and
  2) the work you did passes the tests

...before moving on to another task.

## Your Tasks:

For this homework you need to complete three tasks:

  1) update the `read_high_scores` function inside the `fileio_module.py` file.
  2) update the `write_high_scores` function inside the `fileio_module.py` file.
  3) update the last part of the `run_game_loop` function inside the `engine_module.py` file.


Before we explain the tasks, pay careful attention to the following notes and tips.

Also, read ALL of these notes and instructions before you start your work.

### The Template we provide

Currently, the `fileio_module.py` module has two dummy functions that you need to fill out. Make sure to read the comments that we added in the template code.

The function `run_game_loop` inside the `engine_module.py` already works, but it does not return a sorted dictionary. Your job is to add code at this point:
```
# Save updated scores
  # ---------------
  # first, sort all scores into high_scores_sorted
  # TODO (replace the line below with your own work to sort the scores)
  high_scores = high_scores
```

As the comment indicates, instead of keeping the dummy code `high_scores = high_scores`, you should sort the `high_scores` dictionary by decreasing value (from high to low).

### Expected results:

If you correctly fill out the read and write functions, you should see the file `TTT_high_scores.txt` changing as you play the game.

If you correctly sort the dictionary before returning it from the `run_game_loop` function, then the file `TTT_high_scores.txt` should maintain a proper high-to-low order despite changes i the scores.

A good game to try is a player-vs-player game between players "Pablo" and "Yak" where player "Pablo" wins. This should cause the file contents to go from this:

```
Mar, 7
Yak, 2
Pablo, 1
Computer,-10
```

to this:
```
Mar, 7
Pablo, 2
Yak, 1
Computer,-10
```


## Add Docstrings!

Add a Docstring to the fileio_module functions you'll be updating

# A Note on passing the tests

Any tests are very strict with respect to the format of requested prompts and printouts so pay attention to exactly what is requested and replicate it as exactly as possible.

## Using strings, lists, dictionaries, and files


## Task 1: read_high_scores

These are the steps you need to complete for this function:

 1) open filename for reading
 2) use readlines to get file data into a list of strings
 3) make this list of strings into a dictionary (this will require a LOOP)
 4) and returns the dictionary

### Testing

Try to play the game for a know player name. If the read function works, the terminal should show a printout of the player record.

The pytests that apply here are those called:
  * test_1_1_reads_data_into_dictionary_mar.py
  * test_1_2_reads_data_into_dictionary_yak.py
  * test_1_3_reads_data_into_dictionary_pablo.py
  * test_1_4_reads_data_into_dictionary_computer.py

## Task 2: write_high_scores

These are the steps you need to complete for this function:

1) open filename for writing
2) make a list of strings for writing (this will require a LOOP)
   1) you'll need the string functions: split and strip to clean the strings for use
   1) you'll insert the names as keys and integer scores as values
1) use writelines to write the list of strings to file

### Testing

As mentioned above, a good game to try is a player-vs-player game between players "Pablo" and "Yak" where player "Pablo" wins. This should cause the file contents to go from this:

```
Mar, 7
Yak, 2
Pablo, 1
Computer,-10
```

to this:
```
Mar, 7
Yak, 1
Pablo, 2
Computer,-10
```
Note that here, the sorting has not been completed yet.

The pytests that apply here are those called:

  * test_2_1_writes_data_into_dictionary


## Task 3: run_game_loop

At the end of run_game_loop, the functions imply returns the modified dictionary. Instead of this, you should make sure that you first sort the dictionary and then you return it.

To sort the dictionary, the steps are:

  1) extract the items from the dictionary
  2) convert the items into a list of tuples
  3) sort the list of tuples in reverse and by using the `sort_by_score` function as the sorting function (key)
  3) convert the list of tuples to a dictionary (using the `dict` function ) and overwrite the dictionary called high_scores
  4) return the sorted dictionary

### Testing

As mentioned above, a good game to try is a player-vs-player game between players "Pablo" and "Yak" where player "Pablo" wins. This should cause the file contents to go from this:

```
Mar, 7
Yak, 2
Pablo, 1
Computer,-10
```

to this:
```
Mar, 7
Pablo, 2
Yak, 1
Computer,-10
```

Note that here, the file contents are sorted!

The pytests that apply here are those called:

  * test_3_1_sorts_dictionary_after_game
 

## Your usual issues:

  * Remember that indentation matters everywhere!
  * Remember that a local variable cannot be seen inside a different function unless you return it
  * READ the instructions carefully and ask me over slack if something is unclear

## STEPS TO SOLVE THE HOMEWORK

  1. PLAN your solution in paper
  2. Do a SANITY CHECK of your paper solution with example values
  3. transcribe your paper solution to python in small increments... running the program as you go to make sure you have not introduced syntax errors
  4. once a full function is finished, you should run the TESTS to see if the function makes sense logically.

# Grading

  * **IMPORTANT**: If your code does not compile, you get a 0. so make sure you run your code often (to avoid syntax or runtime errors) and you always have it in a "running" state, even if it does not get the desired results.
  * 100% of your your grade will be the percentage of tests you pass.

---
## Grading criteria:

### General
The submission:

* includes a header with the name of any peers and any references (or -10%)
* runs without syntax errors (or -50%)
* you submitted an incorrect main (or -30%)
* uses appropriate, informative variable names (or -10%)
* adds a few small but informative comments (or -10%)

### Operations
The program:

  * Passes all tests
