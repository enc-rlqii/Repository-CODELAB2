# EXERCISE 1 - ARITHMETIC QUIZ  (designed like a school board)
# HOW THE PROGRAM FLOWS (read this first):
#   1. The window opens on the DIFFICULTY menu          -> displayMenu()
#   2. A level button runs startQuiz(), which resets the score
#      and swaps the menu for the quiz screen            -> startQuiz()
#   3. A new question is made (two numbers + or -)       -> displayProblem()
#   4. Submit / Enter runs checkAnswer(), which asks isCorrect()
#        right first try  = 10 points, right second try = 5 points
#        wrong twice      = 0 points, then the next question
#   5. After question 10 the results appear (score + rank)-> displayResults()
#   6. Play Again goes back to step 1, Quit closes the window
# The design (green board, wooden frame, chalk tray) is all in PART 4.


from tkinter import *
from tkinter import messagebox
import random

# PART 1: THE QUIZ MEMORY
# The values every function reads or changes. They sit at the top so
# any function can use them (functions change them with 'global').
# These remember where the player is in the quiz.
level = 1  # 1 = easy, 2 = moderate, 3 = advanced
score = 0  # points so far
questionNumber = 0  # how many questions have been asked
attempts = 0  # tries used on the question on screen (0, 1 or 2)
correctAnswer = 0  # the right answer to the question on screen


# PART 2: MAKING A QUESTION
# randomInt gives a number that fits the level (1, 2 or 4 digits).
# decideOperation gives "+" or "-" at random.


def randomInt(difficulty):
    # gives back a random number. How big it is depends on the level.
    if difficulty == 1:
        return random.randint(1, 9)  # easy: one digit
    elif difficulty == 2:
        return random.randint(10, 99)  # moderate: two digits
    else:
        return random.randint(1000, 9999)  # advanced: four digits


def decideOperation():
    # picks 0 or 1 at random: 0 gives "+" and 1 gives "-"
    if random.randint(0, 1) == 0:
        return "+"
    else:
        return "-"


# PART 3: MOVING AROUND THE QUIZ
# Each function here changes which screen is showing, or what it says:
# menu -> question -> check answer -> results.


def displayMenu():
    # hide the other two screens, show the difficulty menu
    quizFrame.pack_forget()
    resultFrame.pack_forget()
    menuFrame.pack(pady=30)


def startQuiz(chosenLevel):
    # runs when one of the difficulty buttons is clicked
    global level, score, questionNumber  # "global" lets us change the shared variables
    level = chosenLevel
    score = 0  # start again from zero
    questionNumber = 0
    menuFrame.pack_forget()
    quizFrame.pack(pady=20)
    displayProblem()


def displayProblem():
    # makes a new question and shows it
    global questionNumber, attempts, correctAnswer

    if questionNumber == 10:  # ten questions done, so show the results
        displayResults()
        return

    questionNumber = questionNumber + 1
    attempts = 0  # a new question has had no tries yet

    a = randomInt(level)
    b = randomInt(level)
    operation = decideOperation()

    # work out the right answer now and keep it to check later
    # (a minus question can have a negative answer, for example 34 - 88 = -54)
    if operation == "+":
        correctAnswer = a + b
    else:
        correctAnswer = a - b

    numberLabel.config(
        text="Question " + str(questionNumber) + " of 10      Score: " + str(score)
    )
    problemLabel.config(text=str(a) + " " + operation + " " + str(b) + " =")
    answerEntry.delete(0, END)  # clear the old answer (0 to END means all of it)
    answerEntry.focus_set()  # put the cursor in the box ready to type


def isCorrect(userAnswer, actualAnswer):
    # compares the two answers, shows a message, gives back True or False
    if userAnswer == actualAnswer:
        messagebox.showinfo("Correct", "Correct!")
        return True
    if attempts == 1:
        messagebox.showinfo("Wrong", "Wrong answer. Try one more time!")
    else:
        messagebox.showinfo(
            "Wrong", "Wrong again. The correct answer was " + str(actualAnswer) + "."
        )
    return False


def checkAnswer(event=None):
    # runs when Submit is clicked or Enter is pressed
    # (event=None is only there because pressing a key sends an event; we ignore it)
    global score, attempts

    # int() fails if the box has letters, a decimal or nothing in it
    try:
        userAnswer = int(answerEntry.get())
    except ValueError:
        messagebox.showwarning("Invalid", "Please type a whole number.")
        return  # this does not use up a try

    attempts = attempts + 1
    if isCorrect(userAnswer, correctAnswer):
        if attempts == 1:
            score = score + 10  # right on the first try
        else:
            score = score + 5  # right on the second try
        displayProblem()
    elif attempts == 2:
        displayProblem()  # wrong twice: no points, next question
    else:
        answerEntry.delete(0, END)  # wrong once: clear the box for another go


def displayResults():
    # turns the score into a rank (checked from the top down) and shows it
    if score > 90:
        rank = "A+"
    elif score >= 80:
        rank = "A"
    elif score >= 70:
        rank = "B"
    elif score >= 60:
        rank = "C"
    elif score >= 50:
        rank = "D"
    else:
        rank = "F"

    resultLabel.config(
        text="QUIZ COMPLETE\n\nFinal score: " + str(score) + " / 100\nRank: " + rank
    )
    quizFrame.pack_forget()
    resultFrame.pack(pady=30)


# one small function for each difficulty button
def easy():
    startQuiz(1)


def moderate():
    startQuiz(2)


def advanced():
    startQuiz(3)


# PART 4: THE WINDOW (a classroom school board)
# Nothing below changes how the quiz works. It only builds the look:
#   wooden frame -> green board -> three screens drawn on the board -> chalk tray.
# The three screens (menu, quiz, results) are Frames placed ON the board,
# and displayMenu / startQuiz / displayResults show or hide them.


# segment A: colours and font (change these to restyle the whole board)
WOOD = "#8B5A2B"  # wooden frame around the board
BOARD = "#2F4B3C"  # the green board
CHALK = "#F5F5F0"  # white chalk
YELLOW = "#F4E285"  # yellow chalk, used for headings and the question
TRAY = "#6B4423"  # darker wood for the chalk tray
FONT = "Comic Sans MS"  # handwriting style font so the text looks chalked


# segment B: one small helper so all buttons look like chalk outlines
def chalkButton(parent, text, command, width):
    # flat button with a white chalk border that turns yellow when clicked on
    return Button(
        parent,
        text=text,
        width=width,
        command=command,
        font=(FONT, 12),
        bg=BOARD,
        fg=CHALK,
        activebackground="#456B57",
        activeforeground=YELLOW,
        relief="flat",
        bd=0,
        highlightthickness=2,
        highlightbackground=CHALK,
        highlightcolor=YELLOW,
        cursor="hand2",
    )


# segment C: the window and its wooden frame
root = Tk()
root.title("Arithmetic Quiz")
root.geometry("520x480")
root.config(bg=WOOD)  # the wood shows around the board

# segment D: the green board that holds every screen
board = Frame(root, bg=BOARD, highlightthickness=4, highlightbackground="#3E2A14")
board.pack(fill="both", expand=True, padx=14, pady=(14, 0))
Label(board, text="ARITHMETIC QUIZ", font=(FONT, 14, "bold"), bg=BOARD, fg=YELLOW).pack(
    pady=(12, 0)
)
Frame(board, bg=CHALK, width=220, height=2).pack(
    pady=(2, 0)
)  # a chalk line under the title

# segment E: screen 1, the difficulty menu
menuFrame = Frame(board, bg=BOARD)
Label(
    menuFrame, text="DIFFICULTY LEVEL", font=(FONT, 16, "bold"), bg=BOARD, fg=CHALK
).pack(pady=10)
chalkButton(menuFrame, "1. Easy", easy, 20).pack(pady=5)
chalkButton(menuFrame, "2. Moderate", moderate, 20).pack(pady=5)
chalkButton(menuFrame, "3. Advanced", advanced, 20).pack(pady=5)

# segment F: screen 2, the quiz
quizFrame = Frame(board, bg=BOARD)
numberLabel = Label(quizFrame, font=(FONT, 12), bg=BOARD, fg=CHALK)
numberLabel.pack()
problemLabel = Label(quizFrame, font=(FONT, 28, "bold"), bg=BOARD, fg=YELLOW)
problemLabel.pack(pady=20)
answerEntry = Entry(
    quizFrame,
    font=(FONT, 16),
    width=10,
    justify="center",
    bg="#3A5C4A",
    fg=CHALK,
    insertbackground=CHALK,
    relief="flat",
    highlightthickness=2,
    highlightbackground=CHALK,
    highlightcolor=YELLOW,
)
answerEntry.pack()
answerEntry.bind("<Return>", checkAnswer)  # pressing Enter does the same as Submit
chalkButton(quizFrame, "Submit", checkAnswer, 12).pack(pady=15)

# segment G: screen 3, the results and play again
resultFrame = Frame(board, bg=BOARD)
resultLabel = Label(resultFrame, font=(FONT, 16, "bold"), bg=BOARD, fg=YELLOW)
resultLabel.pack(pady=15)
Label(
    resultFrame,
    text="Would you like to play again?",
    font=(FONT, 12),
    bg=BOARD,
    fg=CHALK,
).pack()
chalkButton(resultFrame, "Play Again", displayMenu, 12).pack(pady=5)
chalkButton(resultFrame, "Quit", root.destroy, 12).pack()

#  segment H: the chalk tray under the board (decoration only)
tray = Frame(root, bg=TRAY, height=22)
tray.pack(fill="x", padx=8, pady=(0, 14))


# segment I: start the program
displayMenu()  # start on the difficulty menu
root.mainloop()  # keep the window open and wait for clicks
