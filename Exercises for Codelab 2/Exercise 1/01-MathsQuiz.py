from tkinter import *
from tkinter import messagebox
import random

# ---------- 1. Variables the whole program shares ----------
# These remember where the player is in the quiz.
level = 1             # 1 = easy, 2 = moderate, 3 = advanced
score = 0             # points so far
questionNumber = 0    # how many questions have been asked
attempts = 0          # tries used on the question on screen (0, 1 or 2)
correctAnswer = 0     # the right answer to the question on screen


# ---------- 2. Functions that make a question ----------
def randomInt(difficulty):
    # gives back a random number. How big it is depends on the level.
    if difficulty == 1:
        return random.randint(1, 9)          # easy: one digit
    elif difficulty == 2:
        return random.randint(10, 99)        # moderate: two digits
    else:
        return random.randint(1000, 9999)    # advanced: four digits


def decideOperation():
    # picks 0 or 1 at random: 0 gives "+" and 1 gives "-"
    if random.randint(0, 1) == 0:
        return "+"
    else:
        return "-"


# ---------- 3. Functions that change what is on screen ----------
def displayMenu():
    # hide the other two screens, show the difficulty menu
    quizFrame.pack_forget()
    resultFrame.pack_forget()
    menuFrame.pack(pady=30)


def startQuiz(chosenLevel):
    # runs when one of the difficulty buttons is clicked
    global level, score, questionNumber       # "global" lets us change the shared variables
    level = chosenLevel
    score = 0                                 # start again from zero
    questionNumber = 0
    menuFrame.pack_forget()
    quizFrame.pack(pady=20)
    displayProblem()


def displayProblem():
    # makes a new question and shows it
    global questionNumber, attempts, correctAnswer

    if questionNumber == 10:                  # ten questions done, so show the results
        displayResults()
        return

    questionNumber = questionNumber + 1
    attempts = 0                              # a new question has had no tries yet

    a = randomInt(level)
    b = randomInt(level)
    operation = decideOperation()

    # work out the right answer now and keep it to check later
    # (a minus question can have a negative answer, for example 34 - 88 = -54)
    if operation == "+":
        correctAnswer = a + b
    else:
        correctAnswer = a - b

    numberLabel.config(text="Question " + str(questionNumber) + " of 10      Score: " + str(score))
    problemLabel.config(text=str(a) + " " + operation + " " + str(b) + " =")
    answerEntry.delete(0, END)                # clear the old answer (0 to END means all of it)
    answerEntry.focus_set()                   # put the cursor in the box ready to type


def isCorrect(userAnswer, actualAnswer):
    # compares the two answers, shows a message, gives back True or False
    if userAnswer == actualAnswer:
        messagebox.showinfo("Correct", "Correct!")
        return True
    if attempts == 1:
        messagebox.showinfo("Wrong", "Wrong answer. Try one more time!")
    else:
        messagebox.showinfo("Wrong", "Wrong again. The correct answer was " + str(actualAnswer) + ".")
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
        return                                # this does not use up a try

    attempts = attempts + 1
    if isCorrect(userAnswer, correctAnswer):
        if attempts == 1:
            score = score + 10                # right on the first try
        else:
            score = score + 5                 # right on the second try
        displayProblem()
    elif attempts == 2:
        displayProblem()                      # wrong twice: no points, next question
    else:
        answerEntry.delete(0, END)            # wrong once: clear the box for another go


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

    resultLabel.config(text="QUIZ COMPLETE\n\nFinal score: " + str(score) + " / 100\nRank: " + rank)
    quizFrame.pack_forget()
    resultFrame.pack(pady=30)


# one small function for each difficulty button
def easy():
    startQuiz(1)


def moderate():
    startQuiz(2)


def advanced():
    startQuiz(3)


# ---------- 4. The window ----------
root = Tk()
root.title("Arithmetic Quiz")
root.geometry("400x320")

# screen 1: the difficulty menu
menuFrame = Frame(root)
Label(menuFrame, text="DIFFICULTY LEVEL", font=("Arial", 16, "bold")).pack(pady=10)
Button(menuFrame, text="1. Easy", width=20, command=easy).pack(pady=5)
Button(menuFrame, text="2. Moderate", width=20, command=moderate).pack(pady=5)
Button(menuFrame, text="3. Advanced", width=20, command=advanced).pack(pady=5)

# screen 2: the quiz
quizFrame = Frame(root)
numberLabel = Label(quizFrame, font=("Arial", 12))
numberLabel.pack()
problemLabel = Label(quizFrame, font=("Arial", 26, "bold"))
problemLabel.pack(pady=20)
answerEntry = Entry(quizFrame, font=("Arial", 16), width=10, justify="center")
answerEntry.pack()
answerEntry.bind("<Return>", checkAnswer)     # pressing Enter does the same as Submit
Button(quizFrame, text="Submit", width=12, command=checkAnswer).pack(pady=15)

# screen 3: the results and play again
resultFrame = Frame(root)
resultLabel = Label(resultFrame, font=("Arial", 16, "bold"))
resultLabel.pack(pady=15)
Label(resultFrame, text="Would you like to play again?", font=("Arial", 12)).pack()
Button(resultFrame, text="Play Again", width=12, command=displayMenu).pack(pady=5)
Button(resultFrame, text="Quit", width=12, command=root.destroy).pack()

displayMenu()       # start on the difficulty menu
root.mainloop()     # keep the window open and wait for clicks