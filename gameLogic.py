# -*- coding: utf-8 -*-

print("Hello! Python is running! Then why don't you go chase it?")
print("test")
from pyscript import when,document
import random

#document.getElementById("test-message").innerText = "Python loaded!"


with open("fourLetters.txt", "r", encoding="utf-8") as file:
    content = file.read()
    fourLetters = content.split()
with open("fiveLetters.txt", "r", encoding="utf-8") as file:
    content = file.read()
    fiveLetters = content.split()
with open("sixLetters.txt", "r", encoding="utf-8") as file:
    content = file.read()
    sixLetters = content.split()
    print("got here")
with open("fourLettersScrab.txt", "r", encoding="utf-8") as file:
    content = file.read()
    fourLettersGuess = content.split()
    print("made fourLettersGuess, element 5:",fourLettersGuess[5])
with open("fiveLettersScrab.txt", "r", encoding="utf-8") as file:
    content = file.read()
    fiveLettersGuess = content.split()
    print("made fiveLettersGuess, element 5:",fiveLettersGuess[5])

with open("sixLettersScrab.txt", "r", encoding="utf-8") as file:
    content = file.read()
    sixLettersGuess = content.split()
    print("made sixLettersGuess, element 6:",fiveLettersGuess[5])


@when("click", "#try-again")
def try_again_click(event):
    start_game(word_length)
  
@when("click", "#letter-choice")
def letter_choice(event):
    print("in letter choice")
    document.getElementById("start-screen").style.display = "block"
    document.getElementById("game-screen").style.display = "none"

@when("click", "#give-up-button")
def give_up(event):
    result_element = document.getElementById("result")
    result_element.textContent = word
    document.getElementById("what-next").style.display = "block"
    document.getElementById("submit-give-up").style.display = "none"



@when("click", "#submit-button")
def check_guess(event):
    guess_element = document.getElementById("guess-input")
    print("Checking your guess!")
    newGuess = guess_element.value.upper()
    print(newGuess)

    result_element = document.getElementById("result")

    if newGuess == word:
        result_element.textContent = "Correct!"
        what_next_element = document.getElementById("what-next")
        what_next_element.style.display = "block"
        document.getElementById("submit-give-up").style.display = "none"

    elif not checkDup(newGuess):
        result_element.textContent = "No duplicate letters"
        print("No Duplicate Letters!")
    elif newGuess not in guessList:
        result_element.textContent = "Guess must be a real word"

        print("Guess must be a real word")



        #end_Game()
    else:
        mergeSet = wordSet.copy()
        guessSet = set(newGuess)
        mergeSet.update(guessSet)
        overlap = 2*word_length - len(mergeSet)
        print(overlap)
        result_element.textContent = newGuess+": "+str(overlap)
    guess_element.value = ""
    guess_element.focus()
def checkDup(word):
    if len(word) != len(set(word)):
        return False
    else:
        return True




def start_game(length):
    global word_length
    global gameWordList
    global guessList
    # Remember the selected word length
    word_length = length
    if word_length == 4:
        gameWordList = fourLetters
        guessList = fourLettersGuess
    elif word_length == 5:
        gameWordList = fiveLetters
        guessList = fiveLettersGuess
    elif word_length == 6:
        gameWordList = sixLetters 
        guessList = sixLettersGuess
    global word
    #print("in startgame method",gameWordList)

    word = gameWordList[random.randint(0,len(gameWordList))]
    print("in startgame method",word)

    global wordSet
    wordSet = set(word)
    print(word)
    print(f"Starting a {word_length}-letter game")

    # Hide the start screen
    document.getElementById("start-screen").style.display = "none"

    # Show the game screen
    document.getElementById("game-screen").style.display = "block"
    document.getElementById("submit-give-up").style.display = "block"
    document.getElementById("what-next").style.display = "none"
    # Update the heading
    document.getElementById("game-title").textContent = (
        f"{word_length}-Letter Word Game"
    )
    document.getElementById("result").textContent = ""
    document.getElementById("guess-input").value = ""
    document.getElementById("guess-input").focus()

def end_Game():
    document.getElementById("start-screen").style.display = "block"
    result_element = document.getElementById("result")
    result_element.textContent = ""


    document.getElementById("game-screen").style.display = "none"

@when("click", "#four-letters")
def choose_four(event):
    start_game(4)


@when("click", "#five-letters")
def choose_five(event):
    start_game(5)


@when("click", "#six-letters")
def choose_six(event):
    start_game(6)
