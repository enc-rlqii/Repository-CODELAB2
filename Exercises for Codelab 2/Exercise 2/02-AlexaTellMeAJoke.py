
# EXERCISE 2 - ALEXA TELL ME A JOKE  (designed like a TV screen)
# HOW THE PROGRAM FLOWS (read this first):
#   1. randomJokes.txt is read once at the start; every line is
#      split at the first "?" into [setup, punchline]       -> PART 1
#   2. "Alexa tell me a Joke" / "Next Joke" run tellJoke():
#      it picks a random joke, shows the setup on the TV screen
#      and only REMEMBERS the punchline                      -> PART 2
#   3. "Show Punchline" runs showPunchline() to reveal it     -> PART 2
#   4. Quit closes the window
# The design (aerial, TV case, screen, control panel) is in PART 3.


import random
import tkinter as tk


# PART 1: THE JOKES FILE
# Open randomJokes.txt and turn every line into [setup, punchline].
# If the file is missing the list stays empty and tellJoke() explains.


FONT = "Comic Sans MS"   # the real font name Tk needs ("ComicSans" is not recognised)

# The jokes file is opened by name, so run the program from the folder that contains it.
# Each line of the file is written as: setup?punchline
FILENAME = "randomJokes.txt"

# Read the file and turn it into a list of jokes. Each joke becomes [setup, punchline]
jokes = []
try:
    with open(FILENAME, encoding="utf-8") as file:  # utf-8 because one joke contains the "…" character
        for line in file:
            line = line.strip()                     # remove the newline at the end of the line
            if "?" in line:                         # skips blank lines and any line without a joke
                jokes.append(line.split("?", 1))    # splits at the FIRST "?" only
except FileNotFoundError:
    pass                                            # jokes stays empty, tellJoke() will explain


# PART 2: THE JOKE FUNCTIONS
# tellJoke shows only the setup, showPunchline reveals the answer.
# The punchline waits in a global variable between the two clicks.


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


# PART 3: THE WINDOW (a television)
# Only the look changes here. From the top down:
#   aerial -> wooden TV case -> black bezel -> blue screen -> control panel -> feet.
# The two Labels on the screen are the same ones tellJoke / showPunchline fill in.


# segment A: colours 
DESK = "#2B2B2B"          # the table the TV stands on
CASE = "#6B4A2F"          # wooden TV case
BEZEL = "#111111"         # black border around the glass
SCREEN = "#0A2342"        # blue glow of the screen
WHITE = "#FFFFFF"
CYAN = "#7FE7FF"          # channel text
BUTTON = "#1E1E1E"        # control panel buttons

# segment B: the window 
root = tk.Tk()
root.title("Joke Assistant")
root.geometry("640x560")                    # wide and tall enough for the TV, because Comic Sans takes more room
root.config(bg=DESK)

# segment C: the aerial (two bent rods drawn on a Canvas) 
aerial = tk.Canvas(root, width=640, height=90, bg=DESK, highlightthickness=0)
aerial.pack()
aerial.create_line(320, 90, 230, 15, fill="#C0C0C0", width=4)       # left rod
aerial.create_line(320, 90, 410, 15, fill="#C0C0C0", width=4)       # right rod
aerial.create_oval(224, 9, 236, 21, fill="#C0C0C0", outline="")     # left tip
aerial.create_oval(404, 9, 416, 21, fill="#C0C0C0", outline="")     # right tip
aerial.create_oval(302, 78, 338, 100, fill="#444444", outline="")   # the little base

# segment D: the TV case, the black bezel and the blue screen 
tvCase = tk.Frame(root, bg=CASE, padx=18, pady=18)
tvCase.pack()
bezel = tk.Frame(tvCase, bg=BEZEL, padx=12, pady=12)
bezel.pack()
screen = tk.Frame(bezel, bg=SCREEN)
screen.pack()

tk.Label(screen, text="CH 07   JOKE CHANNEL", font=(FONT, 10), bg=SCREEN, fg=CYAN, anchor="w").pack(fill="x", padx=12, pady=(8, 0))

# segment E: the two Labels tellJoke and showPunchline write into 
# width is fixed so the screen does not change size when a new joke appears
# wraplength makes long jokes wrap onto extra lines instead of running off the screen
setupLabel = tk.Label(screen, font=(FONT, 13, "bold"), width=40, wraplength=440, height=3, bg=SCREEN, fg=WHITE)
setupLabel.pack(padx=12, pady=(14, 0))
punchlineLabel = tk.Label(screen, font=(FONT, 13), width=40, wraplength=440, height=3, bg=SCREEN, fg=CYAN)
punchlineLabel.pack(padx=12)
tk.Label(screen, text="\u25cf LIVE", font=(FONT, 9), bg=SCREEN, fg="#FF5A5A", anchor="e").pack(fill="x", padx=12, pady=(0, 8))

# segment F: the control panel under the screen (the same four buttons) 
panel = tk.Frame(tvCase, bg=CASE)
panel.pack(pady=(14, 0))
buttons = tk.Frame(panel, bg=CASE)
buttons.pack(side="left")

# grid puts the buttons in two rows and two columns
tk.Button(buttons, font=(FONT, 11), text="Alexa tell me a Joke", width=20, command=tellJoke, bg=BUTTON, fg=WHITE, activebackground="#333333", activeforeground=CYAN).grid(row=0, column=0, padx=4, pady=4)
tk.Button(buttons, font=(FONT, 11), text="Show Punchline", width=20, command=showPunchline, bg=BUTTON, fg=WHITE, activebackground="#333333", activeforeground=CYAN).grid(row=0, column=1, padx=4, pady=4)
tk.Button(buttons, font=(FONT, 11), text="Next Joke", width=20, command=tellJoke, bg=BUTTON, fg=WHITE, activebackground="#333333", activeforeground=CYAN).grid(row=1, column=0, padx=4, pady=4)
tk.Button(buttons, font=(FONT, 11), text="Quit", width=20, command=root.destroy, bg=BUTTON, fg=WHITE, activebackground="#333333", activeforeground=CYAN).grid(row=1, column=1, padx=4, pady=4)

# two knobs on the right of the panel (decoration only)
knobs = tk.Canvas(panel, width=60, height=80, bg=CASE, highlightthickness=0)
knobs.pack(side="left", padx=(10, 0))
knobs.create_oval(10, 6, 50, 36, fill="#CCCCCC", outline="#222222", width=2)
knobs.create_line(30, 21, 30, 9, fill="#222222", width=3)
knobs.create_oval(10, 44, 50, 74, fill="#CCCCCC", outline="#222222", width=2)
knobs.create_line(30, 59, 42, 59, fill="#222222", width=3)

# segment G: the two feet the TV stands on 
feet = tk.Canvas(root, width=640, height=30, bg=DESK, highlightthickness=0)
feet.pack()
feet.create_rectangle(150, 0, 210, 22, fill="#444444", outline="")
feet.create_rectangle(430, 0, 490, 22, fill="#444444", outline="")

# segment H: start the program 
root.mainloop()   # keeps the window open and listening for clicks