# -*- coding: utf-8 -*-

print("Hello! Python is running!")
from pyscript import when,document
import random

@when("click", "#submit-button")
def check_guess(event):
    guess_element = document.getElementById("guess-input")
    print("Checking your guess!")
    print(guess_element.value)

    result_element = document.getElementById("result")

    result_element.textContent = "Correct!"

def checkDup(word):
    if len(word) != len(set(word)):
        return False
    else:
            return True
with open("fourLetters.txt", "r", encoding="utf-8") as file:
    content = file.read()
    fourLetters = content.split()
with open("fiveLetters.txt", "r", encoding="utf-8") as file:
    content = file.read()
    fiveLetters = content.split()
with open("sixLetters.txt", "r", encoding="utf-8") as file:
    content = file.read()
    sixLetters = content.split()
#numLetters = input("How many letters? ")
'''
if numLetters == "4":
    wordLength = 4
    gameWordList = fourLetters
elif numLetters == "5":
    wordLength = 5
    gameWordList = fiveLetters
elif numLetters == "6":
    wordLength =6
    gameWordList = sixLetters
'''
wordLength = 5
gameWordList = fiveLetters
word = gameWordList[random.randint(0,len(gameWordList))]
wordSet = set(word)
print(word)

'''
while newGuess != word:
    newGuess = input("Guess a word: ")
    #may want full list with duplicated and then check each time so that "pzlp" doesn't get hit with "no duplicates"
    #and "moon" doesn't get hit with "not a real word"
    if not checkDup(newGuess):
        print("No Duplicate Letters!")
    if newGuess not in gameWordList:
        print("Guess must be a real word")
    else:
        mergeSet = wordSet.copy()
        guessSet = set(newGuess)
        mergeSet.update(guessSet)
        overlap = 2*wordLength - len(mergeSet)
        print(overlap)
print("Correct!")
'''
