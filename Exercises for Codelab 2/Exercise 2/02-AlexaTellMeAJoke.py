import random
import tkinter as tk

FONT = "Comic Sans MS"   # the real font name Tk needs ("ComicSans" is not recognised)

# The jokes file is opened by name, so run the program from the folder that contains it.
# Each line of the file is written as: setup?punchline
FILENAME = "randomJokes.txt"

# Read the file and turn it into a list of jokes. Each joke becomes [setup, punchline]
jokes = []
try:
    file = open(FILENAME, encoding="utf-8")     # utf-8 because one joke contains the "…" character
    for line in file:
        line = line.strip()                     # remove the newline at the end of the line
        if "?" in line:                         # skips blank lines and any line without a joke
            jokes.append(line.split("?", 1))    # splits at the FIRST "?" only
    file.close()
except FileNotFoundError:
    pass                                        # jokes stays empty, tellJoke() will explain

punchline = ""                              # remembers the punchline of the current joke
def tellJoke():
    "Pick a random joke and show only its setup."
    global punchline
    if len(jokes) == 0:
        setupLabel.config(text="Could not find any jokes in randomJokes.txt")
        return
    joke = random.choice(jokes)
    setupLabel.config(text=joke[0] + "?")   # put back the "?" that split() removed
    punchlineLabel.config(text="")          # hide the previous punchline
    punchline = joke[1]

def showPunchline():
    "Show the punchline below the setup."
    punchlineLabel.config(text=punchline)

root = tk.Tk()
root.title("Joke Assistant")
root.geometry("480x360")                    # a little taller, because Comic Sans takes more room

tk.Button(root, font=(FONT, 11), text="Alexa tell me a Joke", width=22, command=tellJoke).pack(pady=15)

# wraplength makes long jokes wrap onto extra lines instead of running off the window
setupLabel = tk.Label(root, font=(FONT, 13, "bold"), wraplength=440, height=3)
setupLabel.pack()
punchlineLabel = tk.Label(root, font=(FONT, 13), wraplength=440, height=3)
punchlineLabel.pack()

tk.Button(root, font=(FONT, 11), text="Show Punchline", width=22, command=showPunchline).pack(pady=3)
tk.Button(root, font=(FONT, 11), text="Next Joke", width=22, command=tellJoke).pack(pady=3)
tk.Button(root, font=(FONT, 11), text="Quit", width=22, command=root.destroy).pack(pady=3)

root.mainloop()   # keeps the window open and listening for clicks