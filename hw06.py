"""
Name: (put your name here)
Peers: (add any collaborators)
References: (anything you checked to solve this)
"""

def get_words():
    """ Add a Docstring here """
    wlist = []
    while True:
        word = input("Give a word between 1 and 8 characters long: ")
        if " " in word:
            print("Error: You provided more than one word.")
            continue
        if len(word) > 8:
            print("Error: The size is wrong.")
            continue
        if len(word) == 0:
            break
        wlist.append(word)
    return wlist


def get_structured_list(wlist):
    """ Add a Docstring here """
    slist = []
    # adds sublists for lengths 1 through 8
    for i in range(8):
        slist.append([])
    for w in wlist:
        if w not in slist[len(w)-1]:
            slist[len(w)-1].append(w)
    for i in range(8):
        slist[i].sort()
    return slist


## ------- PROVIDED TEMPLATE BELOW THIS LINE

# This is provided as is (DO NOT MODIFY)
def print_structured_list(slist):
    """ Prints each list inside the list of lists using default printing """
    for i in range(len(slist)):
        print (f"words of length {i+1}: \n\t", end = "")
        print(slist[i])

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