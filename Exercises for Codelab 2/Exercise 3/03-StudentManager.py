from tkinter import *
from tkinter import messagebox, simpledialog

# ---------- 1. The data ----------
# Each student is a list: number, name, coursework 1, coursework 2, coursework 3, exam
# For example s[0] is the number, s[1] is the name and s[5] is the exam mark.
# The marks are read from studentMarks.txt when the program starts.
# Line 1 of the file is the number of students, then each line is: number,name,cw1,cw2,cw3,exam
FILENAME = "studentMarks.txt"         # run the program from the folder that contains this file
students = []
fileFound = True
skipped = 0                           # counts damaged lines that could not be read
try:
    file = open(FILENAME, encoding="utf-8")
    file.readline()                   # skip line 1 (the count), the list itself knows how many there are
    for line in file:
        if line.strip() == "":
            continue                  # ignore blank lines
        parts = line.strip().split(",")
        try:
            students.append([int(parts[0]), parts[1].strip(), int(parts[2]), int(parts[3]), int(parts[4]), int(parts[5])])
        except (ValueError, IndexError):
            skipped = skipped + 1     # a damaged line is skipped and reported later
    file.close()
except FileNotFoundError:
    fileFound = False

# The name of each mark and the highest value it can have (used when adding or updating)
labels = ["Coursework 1", "Coursework 2", "Coursework 3", "Exam mark"]
tops = [20, 20, 20, 100]


# ---------- 2. Working things out ----------
def total(s):
    # adds the three coursework marks and the exam mark, so the answer is out of 160
    return s[2] + s[3] + s[4] + s[5]


def percent(s):
    # the percentage of the 160 marks, rounded to 1 decimal place for showing on screen
    p = total(s) * 100 / 160
    # multiply by 10, add 0.5, cut off the decimals, then divide by 10 again
    # this makes a half round UP, so 46.25 becomes 46.3 (Python's round() would give 46.2)
    return int(p * 10 + 0.5) / 10


def grade(s):
    # the grade uses the exact percentage, not the rounded one
    p = total(s) * 100 / 160
    if p >= 70:
        return "A"
    elif p >= 60:
        return "B"
    elif p >= 50:
        return "C"
    elif p >= 40:
        return "D"
    else:
        return "F"


# ---------- 3. Putting text on the screen ----------
def show(text):
    # the big box on the right is locked so the user cannot type in it
    # a locked box cannot be changed, so unlock it, swap the text, then lock it again
    output.config(state=NORMAL)
    output.delete("1.0", END)             # "1.0" means line 1, character 0: the very start
    output.insert(END, text)
    output.config(state=DISABLED)


def table(list1):
    # builds the rows of text for a list of students (used by every menu item)

    # find the longest name so every column lines up underneath its heading
    width = 0
    for s in list1:
        if len(s[1]) > width:
            width = len(s[1])
    width = width + 3                     # a little gap after the longest name

    # ljust(9) pads the text with spaces on the right until it is 9 characters wide
    text = "Name".ljust(width) + "Number".ljust(9) + "Coursework".ljust(13)
    text = text + "Exam".ljust(10) + "Overall %".ljust(11) + "Grade\n"
    text = text + "-" * (width + 49) + "\n"      # a line of dashes under the headings
    for s in list1:
        text = text + s[1].ljust(width) + str(s[0]).ljust(9)
        text = text + (str(s[2] + s[3] + s[4]) + "/60").ljust(13)     # total coursework out of 60
        text = text + (str(s[5]) + "/100").ljust(10)
        text = text + (str(percent(s)) + "%").ljust(11) + grade(s) + "\n"
    return text


def saveStudents():
    # writes the whole list back to the file, so add, delete and update are kept
    try:
        file = open(FILENAME, "w", encoding="utf-8")
        file.write(str(len(students)) + "\n")          # line 1: how many students
        for s in students:
            file.write(str(s[0]) + "," + s[1] + "," + str(s[2]) + "," + str(s[3]) + "," + str(s[4]) + "," + str(s[5]) + "\n")
        file.close()
    except OSError:
        messagebox.showerror("Save failed", "Could not save " + FILENAME + ".")


def noStudents():
    # if the list is empty, say so and give back True so the caller can stop
    if len(students) == 0:
        show("There are no student records.")
        return True
    return False


# ---------- 4. Finding and checking students ----------
def findStudent(title):
    # asks for a number or a name and gives back that student's list (or None)
    answer = simpledialog.askstring(title, "Enter the student number or name:")
    if answer is None:                    # the user pressed Cancel
        return None
    answer = answer.strip().lower()       # remove extra spaces and ignore capital letters
    for s in students:
        # the number is stored as a number, so turn it into text before comparing
        if str(s[0]) == answer or s[1].lower() == answer:
            return s
    messagebox.showinfo("Not found", "No student matches \"" + answer + "\".")
    return None


def numberTaken(number, ignore=None):
    # True if a different student already has this number
    # "ignore" is the student being updated, so they can keep their own number
    # (ignore=None means it is optional: adding a student does not need it)
    for s in students:
        if s[0] == number and s is not ignore:
            messagebox.showinfo("Number in use", str(number) + " already belongs to " + s[1] + ".")
            return True
    return False


# ---------- 5. The menu items ----------
def viewAll():
    # menu item 1
    if noStudents():
        return
    add = 0
    for s in students:
        add = add + total(s) * 100 / 160      # add up every student's percentage
    average = int(add / len(students) * 10 + 0.5) / 10      # divide by the number of students, round the same way
    summary = "\nNumber of students in the class: " + str(len(students))
    summary = summary + "\nAverage percentage mark: " + str(average) + "%"
    show("ALL STUDENT RECORDS\n\n" + table(students) + summary)


def viewOne():
    # menu item 2
    s = findStudent("View a student record")
    if s is not None:                     # None means they cancelled or nobody matched
        show("STUDENT RECORD\n\n" + table([s]))      # table() wants a list, so put s inside [ ]


def showExtreme(word):
    # menu items 3 and 4: word is "HIGHEST" or "LOWEST"
    if noStudents():
        return
    totals = []
    for s in students:
        totals.append(total(s))
    if word == "HIGHEST":
        best = max(totals)                # max() and min() find the biggest and smallest in a list
    else:
        best = min(totals)
    found = []                            # a list, because more than one student can tie
    for s in students:
        if total(s) == best:
            found.append(s)
    show("STUDENT WITH THE " + word + " TOTAL SCORE (" + str(best) + " / 160)\n\n" + table(found))


def highest():
    showExtreme("HIGHEST")


def lowest():
    showExtreme("LOWEST")


def sortRecords():
    # menu item 5: this only changes what is shown, the real list stays in the same order
    if noStudents():
        return
    ascending = messagebox.askyesno("Sort", "Sort by overall percentage.\n\nYes = ascending (lowest first)\nNo = descending (highest first)")
    # sorted() makes a new sorted list. key=total means "sort by each student's total"
    if ascending:
        ordered = sorted(students, key=total)
        word = "ASCENDING"
    else:
        ordered = sorted(students, key=total, reverse=True)
        word = "DESCENDING"
    show("STUDENTS SORTED BY OVERALL PERCENTAGE (" + word + ")\n\n" + table(ordered))


def addStudent():
    # menu item 6: ask for each piece in turn. Cancel at any point stops without adding anything
    # askinteger refuses numbers outside minvalue and maxvalue, so no extra checking is needed
    number = simpledialog.askinteger("Add a student", "Student number (1000-9999):", minvalue=1000, maxvalue=9999)
    if number is None or numberTaken(number):
        return
    name = simpledialog.askstring("Add a student", "Student name:")
    if name is None or name.strip() == "":
        return
    if "," in name:                       # a comma would break the file format
        messagebox.showwarning("Invalid name", "Names cannot contain a comma.")
        return
    record = [number, name.strip()]
    for i in range(4):                    # i goes 0, 1, 2, 3: one turn for each mark
        mark = simpledialog.askinteger("Add a student", labels[i] + " (0-" + str(tops[i]) + "):", minvalue=0, maxvalue=tops[i])
        if mark is None:
            return
        record.append(mark)
    students.append(record)
    saveStudents()
    show("STUDENT ADDED\n\n" + table([record]))


def deleteStudent():
    # menu item 7
    s = findStudent("Delete a student record")
    # askyesno gives True for Yes and False for No, so it only deletes when they say Yes
    if s is not None and messagebox.askyesno("Confirm", "Delete " + s[1] + " (" + str(s[0]) + ")?"):
        students.remove(s)
        saveStudents()
        show("STUDENT DELETED\n\n" + s[1] + " (" + str(s[0]) + ") was removed.\n\n" + str(len(students)) + " students remain.")


def updateStudent():
    # menu item 8: find the student, then ask which part to change
    s = findStudent("Update a student record")
    if s is None:
        return
    choice = simpledialog.askinteger("Update", "What do you want to change?\n\n1. Name\n2. Student number\n3. Coursework 1\n4. Coursework 2\n5. Coursework 3\n6. Exam mark\n\nType 1-6:", minvalue=1, maxvalue=6)
    if choice is None:
        return
    # s is the real list inside students, so changing s changes the student's record
    if choice == 1:
        name = simpledialog.askstring("Update", "New name:")
        if name is not None and "," in name:
            messagebox.showwarning("Invalid name", "Names cannot contain a comma.")
        elif name is not None and name.strip() != "":
            s[1] = name.strip()
            saveStudents()
    elif choice == 2:
        number = simpledialog.askinteger("Update", "New student number (1000-9999):", minvalue=1000, maxvalue=9999)
        if number is not None and not numberTaken(number, s):
            s[0] = number
            saveStudents()
    else:
        i = choice - 3                    # choices 3 to 6 become 0 to 3, to pick from labels and tops
        mark = simpledialog.askinteger("Update", "New " + labels[i] + " (0-" + str(tops[i]) + "):", minvalue=0, maxvalue=tops[i])
        if mark is not None:
            s[choice - 1] = mark          # choice 3 is position 2 in the list, 4 is 3, and so on
            saveStudents()
    show("STUDENT RECORD\n\n" + table([s]))


# ---------- 6. The window ----------
root = Tk()
root.title("Student Manager")
root.geometry("950x480")

# left side: a Frame holds the menu buttons
# command=viewAll has no brackets on purpose: it means "run this when clicked", not "run it now"
menu = Frame(root)
menu.pack(side="left", padx=10, pady=10)
Label(menu, text="MENU", font=("Arial", 14, "bold")).pack(pady=5)
Button(menu, text="1. View all student records", width=38, anchor="w", command=viewAll).pack(pady=3)
Button(menu, text="2. View individual student record", width=38, anchor="w", command=viewOne).pack(pady=3)
Button(menu, text="3. Show student with highest total score", width=38, anchor="w", command=highest).pack(pady=3)
Button(menu, text="4. Show student with lowest total score", width=38, anchor="w", command=lowest).pack(pady=3)
Button(menu, text="5. Sort student records", width=38, anchor="w", command=sortRecords).pack(pady=3)
Button(menu, text="6. Add a student record", width=38, anchor="w", command=addStudent).pack(pady=3)
Button(menu, text="7. Delete a student record", width=38, anchor="w", command=deleteStudent).pack(pady=3)
Button(menu, text="8. Update a student record", width=38, anchor="w", command=updateStudent).pack(pady=3)
Button(menu, text="Quit", width=38, anchor="w", command=root.destroy).pack(pady=3)

# right side: the output box (Courier is a font where every letter is the same width, so columns line up)
# wrap="none" stops long lines folding onto the next line, which would break the columns
scroll = Scrollbar(root)
scroll.pack(side="right", fill="y", pady=10)
output = Text(root, font=("Courier", 10), wrap="none", state="disabled", yscrollcommand=scroll.set)
output.pack(side="left", fill="both", expand=True, pady=10)
scroll.config(command=output.yview)       # joins the scroll bar and the box so each controls the other

if not fileFound:
    messagebox.showwarning("File not found", "Could not find " + FILENAME + ". Run the program from the folder that contains it.")
elif skipped > 0:
    messagebox.showwarning("Damaged lines", str(skipped) + " line(s) in " + FILENAME + " could not be read and were skipped.")
show("Welcome to the Student Manager.\n\nLoaded " + str(len(students)) + " student records from " + FILENAME + ".\nChanges are saved to the file.\n\nChoose an option from the menu on the left.")
root.mainloop()       # keeps the window open and waits for clicks