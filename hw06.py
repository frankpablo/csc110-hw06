"""
Name: (put your name here)
Peers: (add any collaborators)
References: (anything you checked to solve this)
"""

def get_words():
    """ Add a Docstring here """
    # TODO: REPLACE your own code instead of the two lines below
    wlist = []
    return wlist


def get_structured_list(wlist):
    """ Add a Docstring here """
    # TODO: REPLACE your own code instead of the two lines below
    slist = []
    return slist


## ------- PROVIDED TEMPLATE BELOW THIS LINE
# This is provided as is (DO NOT MODIFY)
def print_structured_list(slist):
    """ Prints each list inside the list of lists using default printing """
    for i in range(len(slist)):
        print (f"words of length {i+1}: \n\t", end = "")
        print(slist[i])

# This is provided as is (DO NOT MODIFY)
def main ():
    """ calls the other functions in order"""

    # This is here for ease of use only
    # you MUST submit with this part commented
    # wlist = ["first", "second", "third", "one", "two", "three",
    #   "a", "word", "of", "short", "length", "in", "here",
    #   "small", "is", "longer", "than", "big",
    #   "observe", "has", "seven", "letters",
    #   "eight", "is", "the", "absolute", "maximum",
    #     "in", "this", "language"]

    # you MUST submit with this part uncommented
    wlist = get_words()

    print(f"Input list: \n {wlist}")

    # Call the structured list maker
    slist = get_structured_list(wlist)

    # printout of the findings
    print_structured_list(slist)

    print("The End")

# Do not modify these two lines
if __name__ == "__main__":
    main()