# Repository-CODELAB2
## Python Tkinter Exercises

Three small GUI programs written in Python with Tkinter. No extra packages are needed.

### How to run

- Install Python 3 (Tkinter comes with it on Windows and macOS)
- Open a terminal in the folder that holds the files
- Run one program, for example: `python 01-MathsQuiz.py`

### 01-MathsQuiz.py - Arithmetic Quiz

- Choose a difficulty: easy (1 digit), moderate (2 digits) or advanced (4 digits)
- 10 random `+` or `-` questions, with two attempts per question
- Scoring: 10 points for a correct first try, 5 for a correct second try
- The final score gives a rank: A+ (over 90), A, B, C, D or F
- A replay prompt appears at the end
- Main functions: `displayMenu`, `randomInt`, `decideOperation`, `displayProblem`, `isCorrect`, `displayResults`

### 02-AlexaTellMeAJoke.py - Joke Assistant

- Buttons: "Alexa tell me a Joke", "Show Punchline", "Next Joke" and "Quit"
- Jokes are read from `randomJokes.txt`, one per line, written as `setup?punchline`
- `randomJokes.txt` must be in the folder you run the program from
- The file is read as UTF-8
- If the file is missing, the window shows a message instead of a joke
- The font is Comic Sans MS, and Tkinter uses a default font if it is not installed

### 03-StudentManager.py - Student Manager

- The menu has 8 options:
  - 1: view all students
  - 2: view one student
  - 3: highest total
  - 4: lowest total
  - 5: sort
  - 6: add
  - 7: delete
  - 8: update
- Each record shows name, number, coursework total (out of 60), exam mark (out of 100), overall percentage (out of 160) and grade
- Grades: A is 70% or more, B 60-69, C 50-59, D 40-49, F under 40
- The class summary shows the number of students and the average percentage
- The marks are stored inside the program, so no text file is needed
- Add, delete and update changes last only while the program is open

### Tkinter concepts used

- `Frame`, `Label`, `Button`, `Entry`, `Text` and `Scrollbar` widgets
- `pack` layouts, and `pack_forget` to switch between screens
- `messagebox` and `simpledialog` pop-up windows
- `command=` callbacks and `bind("<Return>")`
- A read-only `Text` box (state `NORMAL` while editing, `DISABLED` afterwards)
