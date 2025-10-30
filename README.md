---
title: |
  \vspace{-2cm} CSC 110\
  Introduction to Computer Science
subtitle: |
  **Homework Assignment 6**\
  Work with Strings, Lists, and Loops
geometry: margin=2cm 
header-includes: |
  \setlength{\headsep}{1cm}
  \usepackage{color}  
output:
  pdf_document:
    highlight-style: monochrome
---

\vspace{-5\baselineskip}

**Due: On the Friday of lecture 24, by 8 PM**


# Objective

In this homework we are going to use loops, lists, and String operations to construct a table of words sorted by length and alphabetically.

The theme of this homework is a **string processing with lists**.

Example: 
The program should ask the user for several words with sizes bwtween 1 and 8 characters long, and the moment the user enters a string of length 0 (empty word), the a sorted table of the words should be printed out.

If the user inputs the following sequence of words:
"all", "valid", "words", "go", "into", "the", "input", "list", "but", "repeated", "words", "are", "not", "kept", "and", "the", "printed", "list", "is", "by", "length", "and", "in", "order", ""

The last (empty word) causes the program to print the sorted list of lists sorted by length and alphabetically:

```
Input list: 
 ['all', 'valid', 'words', 'go', 'into', 'the', 'input', 'list', 'but', 'repeated', 
 'words', 'are', 'not', 'kept', 'and', 'the', 'printed', 'list', 'is', 'by', 'length', 
 'and', 'in', 'order', '']
words of length 1: 
    []
words of length 2: 
    ['by', 'go', 'in', 'is']
words of length 3: 
    ['all', 'and', 'are', 'but', 'not', 'the']
words of length 4: 
    ['into', 'kept', 'list']
words of length 5: 
    ['input', 'order', 'valid', 'words']
words of length 6: 
    ['length']
words of length 7: 
    ['printed']
words of length 8: 
    [repeated']
The End
```

Note that empty lists are still displayed as empty.


## Before you code: A PLAN

I will ask you to **plan before you code.**
If you don't plan the idea before using the keyboard, you might get a bit lost.
If you need any help or want to debug, the FIRST THING I will ask you to show me will be your plan. 

  * Your plan can be a diagram of steps, a set of steps written in bullet-points, even using semi-python notes.
  * You should make this before you start editing the program.
  * You should have also considered potential errors in your logic before you start editing the program.

Try coming up with the solution by yourself. If you get stuck, you can check out the hints provided at the bottom of the instructions: a visualization of the series of steps that your program should complete.

## Your Tasks:

For this homework you need to complete three tasks: 

  1) Make the `get_words` function with input checking.
  2) Make the `get_structured_list` function
  3) Add DocStrings and comments to functions

Before we explain the tasks, pay careful attention to the following notes and tips.

Also, read ALL of these notes and instructions before you start your work.

### The Template we provide

We provide a main that first calls the `get_words`, the `get_structured_list`, and then the `print_structured_list` function.

However, since it is tiresome to enter many input words every time you run the code, we have provided an alternative code block that can be used instead of the call `wlist = get_words()`:

While you work on the `get_structured_list` and `print_structured_list` functions, you can comment out the line `wlist = get_words()`, and instead use this block of code:

```python
wlist = ["first", "second", "third", "one", "two", "three",
"a", "word", "of", "short", "length", "in", "here", 
"small", "is", "longer", "than", "big",
"observe", "has", "seven", "letters",
"eight", "is", "the", "absolute", "maximum",
 "in", "this", "language"]
```

However, **WHEN YOU ARE DONE, YOU MUST SUBMIT THE CODE WITH the hardcoded wlist commented and the line `wlist = get_words()` uncommented**.

If you don't do this, you will lose points.



### Expected printout:

So you understand what we are shooting for, an example run looks like this:

```
Give a word between 1 and 8 characters long: two words
Error: You provided more than one word.
Give a word between 1 and 8 characters long: wordtoolong
Error: The size is wrong.
Give a word between 1 and 8 characters long: all  
Give a word between 1 and 8 characters long: valid
Give a word between 1 and 8 characters long: words
Give a word between 1 and 8 characters long: go
Give a word between 1 and 8 characters long: into
Give a word between 1 and 8 characters long: the
Give a word between 1 and 8 characters long: input
Give a word between 1 and 8 characters long: list
Give a word between 1 and 8 characters long: but
Give a word between 1 and 8 characters long: repeated
Give a word between 1 and 8 characters long: words
Give a word between 1 and 8 characters long: are
Give a word between 1 and 8 characters long: not
Give a word between 1 and 8 characters long: kept
Give a word between 1 and 8 characters long: and
Give a word between 1 and 8 characters long: the
Give a word between 1 and 8 characters long: printed
Give a word between 1 and 8 characters long: list
Give a word between 1 and 8 characters long: is
Give a word between 1 and 8 characters long: by
Give a word between 1 and 8 characters long: length
Give a word between 1 and 8 characters long: and
Give a word between 1 and 8 characters long: in
Give a word between 1 and 8 characters long: order
Give a word between 1 and 8 characters long: 
Input list: 
 ['all', 'valid', 'words', 'go', 'into', 'the', 'input', 'list', 'but', 'repeated', 
 'words', 'are', 'not', 'kept', 'and', 'the', 'printed', 'list', 'is', 'by', 'length', 
 'and', 'in', 'order', '']
words of length 1: 
    []
words of length 2: 
    ['by', 'go', 'in', 'is']
words of length 3: 
    ['all', 'and', 'are', 'but', 'not', 'the']
words of length 4: 
    ['into', 'kept', 'list']
words of length 5: 
    ['input', 'order', 'valid', 'words']
words of length 6: 
    ['length']
words of length 7: 
    ['printed']
words of length 8: 
    [repeated']
The End
```

If you just run the program with the line `wlist = get_words()` commented, you get:

```
Input list: 
 ['first', 'second', 'third', 'one', 'two', 'three', 'a', 'word', 'of', 'short','length', 
 'in', 'here', 'small', 'is', 'longer', 'than', 'big', 'observe', 'has', 'seven', 'letters', 
 'eight', 'is', 'the', 'absolute', 'maximum', 'in', 'this', 'language']
words of length 1: 
    ['a']
words of length 2: 
    ['in', 'is', 'of']
words of length 3: 
    ['big', 'has', 'one', 'the', 'two']
words of length 4: 
    ['here', 'than', 'this', 'word']
words of length 5: 
    ['eight', 'first', 'seven', 'short', 'small', 'third', 'three']
words of length 6: 
    ['length', 'longer', 'second']
words of length 7: 
    ['letters', 'maximum', 'observe']
words of length 8: 
    ['absolute', 'language']
The End
```

## Add Docstrings!
Add a Docstring to every function to explain what they do.
Examples can be seen in the TTT Version 3 Model program (see the class resources).

# A Note on passing the tests

Any tests are very strict with respect to the format of requested prompts and printouts so pay attention to exactly what is requested and replicate it as exactly as possible.

## Using strings, characters, and loops with lists

  * In this homework, we'll be using nested loops to compare a character inside one word to another character inside a second word. remember that the comparison operator is `==`
  * to obtain the length of a word (to help you with loop limits or to check word length) you can use the `len` function. For example : `len(word)` returns the length of the word.
  * Check your notes for the different ways to use a for loop. In one way we use range to vary a iteration variable through a set of integers; In another way, we simply have the iteration variable take each of the values contained inside a list (this is the one you'll need). Check chapters 4.4.to 4.6 in our book: [How to Think like a Computer Scientist: Interactive Edition](https://runestone.academy/ns/books/published/smithcollege_thinkcspy_csc110-05_fall23/index.html)

## Task 1: get_words

The `get_words` function repeatedly asks for a single word (no spaces) from the user that has at least 1 character and no more than 8. If the word is correct, it is appended to a list, if it is not, an error message is printed and the request is made again; if the user enters nothing, the list is returned.

### define the function

For this problem, you need to define the function by yourself from scratch. 
It needs no input parameters but it returns a list of strings.

**Tip**: Try it by yourself first, but if you get stuck: see homework 4 and 5 as inspiration. However, this is slightly different in that you need to build up a list.

The actions inside the while loop should be:

  1. ask for a string with the prompt: `"Give a word between 1 and 8 characters long: "`
  2. If the word has a space (" ") `in` the word, you should print the message `"Error: You provided more than one word."` and make sure the loop repeats by using `continue` to restart the loop. If it does not have a loop, go to the next check.
  3. If the word has more than 8 characters, you should print the message `"Error: The size is wrong."` and make sure the loop repeats by using `continue` to restart the loop.
  4. If the word has correct format, append it to a list.
  5. If the word is 0 characters long, return the list.

Note that the empty word that the user enters to get out of this function should NOT be added to the list!

### Testing

We provide three tests to see if the `get_words` function is correct.

Note that the tests do not pass if you have not uncommented the line `wlist = get_words()`

## Task 2: get_structured_list

The `get_structured_list` function gets a list of words as input and returns a list of sublists.

### define the function

For this problem, you need to define the function by yourself from scratch. 

It needs, as input, the list created in the previous function. It will return a list of sublists, where the first sublist is the set of words with length 1, sorted alphabetically; the second sublist is the set of words with length 2, sorted alphabetically; and so on, until a length of 8. 

Note that a list of sublists is just a list. It just happens to have, as elements, other lists.


The actions inside the while loop should be:

  1. prepare the list of sublists: It is a good idea to set up a list with 8 empty sublists inside of it. Let's call the big list the **structured list**
  2. for each word in the input list, append it to the correct sublist of the structured list. Note that you should not append it if it is already inside the sublist.
  3. once all words have been added, sort each sublist  alphabetically and return the structured list.

### Testing

We provide several tests to see if the `get_structured_list` function is correct. 



## Your usual issues:

  * Remember that indentation matters everywhere!
  * Remember that a local variable cannot be seen inside a different function unless you return it
  * READ the instructionns carefully and ask me over slack if something is unclear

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

To pass all tests:

* prints the error message for words that are too short
* prints the error message for more than one word
* after a word-with-spaces error, it should not add a word and retry 
* after a word-too-short error, it should not add a word and retry 
* after an empty word, it should not add a word and return 
* prints out the input list after all valid words were added and the user pressed return without indicating a word (empty word)
* the structured list is constructed with words by size and in alphabetical order (several tests)
* the structured list does not contain repeated words