#Scramble given numbers in a "Riffle Shuffle" style with perfect shuffling (i.e. Our shuffle will grab from each of our sub decks in an interchanging order when recombing to make the deck)
import sys
import random

DEBUG_FLAG = False

#Debug Flag
if sys.argv.count("-debug") >= 1:
    DEBUG_FLAG = True



#input values
#TODO: Modify the input code so that it can read from files, as well as from user input
scrambleArr = input("Please input an string of number to scramble: ")
scrambleArr = scrambleArr.split()
scrambleArr = list(map(int, scrambleArr))
scrambleSize = len(scrambleArr)

if scrambleSize <= 1:
    print("ERROR: SIZE OF ARRAY IS <= 1, CANNOT BE SCRAMBLED")
    sys.exit(1)

#TEST
if DEBUG_FLAG:
    for x in scrambleArr:
        print(x)

#Find amount of times we shuffle
deckShuffle = input("Please input the amount of times we will scramble this deck: ")
deckShuffle = int(deckShuffle)
if deckShuffle < 1:
    print("ERROR: SIZE OF THE SPLIT DECKS ARE LESS THAN 1")
    sys.exit(1)

#preform the shuffle
while deckShuffle > 0:
    #Split the deck into two subdecks
    deckA = [] 
    deckB = []

    #determine the if we have an even amount of cards for fill the array, if not give deckA priority for remainding card
    if scrambleSize % 2 == 0:
        deckALen = int(scrambleSize / 2)
        deckBLen = int(scrambleSize / 2)
    else:
        deckALen = int(scrambleSize / 2) + 1
        deckBLen = int(scrambleSize / 2)

    #Full subdecks cards from main deck
    for i in range(deckALen):
        deckA.insert(i, scrambleArr.pop())

    for j in range(deckBLen):
        deckB.insert(j, scrambleArr.pop())

    #TEST
    if DEBUG_FLAG:
        print("Deck A:")
        for x in deckA:
            print(x)
        print()

        #TEST
        print("Deck B:")
        for x in deckB:
            print(x)
        print()

    

    #create new array
    tempArr = []
    for i in range(scrambleSize):
        if i % 2 == 0 and len(deckA) != 0:
            tempArr.insert(i, deckA.pop())
        elif len(deckB) != 0: 
            tempArr.insert(i, deckB.pop())

    #TEST:
    if DEBUG_FLAG:
        print("Scramble Complete:")
        for x in tempArr:
            print(x)
        print()
    scrambleArr = tempArr
    deckShuffle = deckShuffle - 1

#TEST
print("Final Output:")
for x in scrambleArr:
    print(x, end=" ")
print()


    
    


