import tkinter as tk
from tkinter import messagebox
import time
import random
import csv
import os
from datetime import datetime                                                                                   
try:
    from openpyxl import Workbook, load_workbook
    OPENPYXL_AVAILABLE = True
except ImportError:
    Workbook = None
    load_workbook = None
    OPENPYXL_AVAILABLE = False

# Programming Fundamentals Questions (For Engineering)
questions = [
    {
        'question': 'What is the output of the following code: print(2 + 3 * 4)',
        'options': ['14', '20', '24', '11'],
        'correct': 0
    },
    {
        'question': 'Which of the following is a mutable data type in Python?',
        'options': ['int', 'str', 'list', 'tuple'],
        'correct': 2
    },
    {
        'question': 'What keyword is used to define a function in Python?',
        'options': ['def', 'function', 'func', 'define'],
        'correct': 0
    },
    {
        'question': 'What does the \'if\' statement do?',
        'options': ['Loops through items', 'Executes code conditionally', 'Defines a function', 'Imports a module'],
        'correct': 1
    },
    {
        'question': 'Which loop is used when you know the number of iterations?',
        'options': ['while', 'for', 'do-while', 'repeat'],
        'correct': 1
    },
    {
        'question': 'What is the purpose of the \'return\' statement in a function?',
        'options': ['To print output', 'To exit the function and return a value', 'To define variables', 'To import libraries'],
        'correct': 1
    },
    {
        'question': 'Which of these is not a basic data type in Python?',
        'options': ['int', 'float', 'str', 'array'],
        'correct': 3
    },
    {
        'question': 'What does the \'len()\' function do?',
        'options': ['Calculates length of a string/list', 'Finds maximum value', 'Sorts items', 'Reverses order'],
        'correct': 0
    },
    {
        'question': 'How do you access the first element of a list named \'my_list\'?',
        'options': ['my_list[0]', 'my_list[1]', 'my_list.first()', 'my_list(0)'],
        'correct': 0
    },
    {
        'question': 'What is the difference between \'==\' and \'is\' in Python?',
        'options': ['No difference', '== compares values, is compares identity', 'is compares values, == compares identity', 'Both compare identity'],
        'correct': 1
    },
    {
        'question': 'What will be the output of bool(0)?',
        'options': ['True', 'False', '0', 'Error'],
        'correct': 1
    },
    {
        'question': 'Which of the following is used to handle exceptions in Python?',
        'options': ['try-except', 'if-else', 'for loop', 'def'],
        'correct': 0
    },
    {
        'question': 'What is a variable?',
        'options': ['A fixed value', 'A container for storing data', 'A type of loop', 'A function'],
        'correct': 1
    },
    {
        'question': 'What does \'break\' do in a loop?',
        'options': ['Skips to next iteration', 'Exits the loop', 'Continues execution', 'Restarts the loop'],
        'correct': 1
    },
    {
        'question': 'Which operator is used for exponentiation in Python?',
        'options': ['^', '**', '*', '//'],
        'correct': 1
    }
]

# Shuffle questions for randomization
random.shuffle(questions)


class MCQApp:
    def __init__(self, root):
        self.root = root
        self.root.title("MCQ Test Application")
        self.root.geometry('1024x768')
        self.course_name = "Programming Fundamentals - Engineering Course"
        self.test_duration = 1  # in minutes
        self.remaining_time = self.test_duration * 60  # in seconds
        self.timer_id = None
        self.student_name = ""
        self.reg_number = ""
        self.answers = []
        self.current_question = 0
        self.correct_answers = 0
        self.emergency_key_combo = []  # Track key presses for emergency exit
        self.show_login()

    def show_login(self):
        # Main container for centering
        main_frame = tk.Frame(self.root)
        main_frame.pack(fill=tk.BOTH, expand=True)

        # Course name label at the top (big)
        course_label = tk.Label(main_frame, text=self.course_name, font=(
            "Calibri", 24, "bold"), fg="#2984df")
        course_label.pack(pady=20)

        # Test title
        title_label = tk.Label(main_frame, text="MCQ Test",
                               font=("Calibri", 18, "bold"))
        title_label.pack(pady=10)

        # Time display
        time_label = tk.Label(
            main_frame, text=f"Test Duration: {self.test_duration} minutes", font=("Calibri", 14))
        time_label.pack(pady=10)

        # Centered login form frame
        self.login_frame = tk.Frame(main_frame)
        self.login_frame.pack(expand=True, pady=30)

        tk.Label(self.login_frame, text="Full Name:", font=(
            "Calibri", 12)).grid(row=0, column=0, padx=10, pady=5)
        self.name_entry = tk.Entry(self.login_frame, font=("Calibri", 12))
        self.name_entry.grid(row=0, column=1, padx=10, pady=5)

        tk.Label(self.login_frame, text="Registration Number:", font=(
            "Calibri", 12)).grid(row=1, column=0, padx=10, pady=5)
        self.reg_entry = tk.Entry(self.login_frame, font=("Calibri", 12))
        self.reg_entry.grid(row=1, column=1, padx=10, pady=5)

        tk.Button(self.login_frame, text="Start Test", command=self.start_countdown, font=(
            "Calibri", 12)).grid(row=2, column=0, columnspan=2, pady=20)

    def start_countdown(self):
        self.student_name = self.name_entry.get().strip()
        self.reg_number = self.reg_entry.get().strip()
        if not self.student_name or not self.reg_number:
            messagebox.showerror(
                "Error", "Please enter both Full Name and Registration Number.")
            return

        self.login_frame.destroy()
        self.countdown_frame = tk.Frame(self.root)
        self.countdown_frame.pack(expand=True)

        self.countdown_label = tk.Label(
            self.countdown_frame, text="Test starts in 5 seconds", font=("Calibri", 20))
        self.countdown_label.pack(expand=True)

        self.countdown(5)

    def countdown(self, seconds):
        if seconds > 0:
            self.countdown_label.config(
                text=f"Test starts in {seconds} seconds")
            self.root.after(1000, self.countdown, seconds - 1)
        else:
            self.countdown_frame.destroy()
            self.start_test()

    def start_test(self):
        # Secure environment
        self.root.attributes('-fullscreen', True)
        self.root.protocol('WM_DELETE_WINDOW', lambda: None)
        self.root.bind('<Alt-Tab>', lambda e: 'break')
        self.root.bind('<KeyPress>', self.disable_shortcuts)
        self.root.focus_force()

        self.test_frame = tk.Frame(self.root)
        self.test_frame.pack(fill=tk.BOTH, expand=True, padx=50, pady=50)

        # Timer display at the top
        timer_frame = tk.Frame(self.test_frame)
        timer_frame.pack(pady=10)
        tk.Label(timer_frame, text="Time Remaining:", font=(
            "Calibri", 14, "bold")).pack(side=tk.LEFT, padx=5)
        self.timer_label = tk.Label(timer_frame, text=self.format_time(
            self.remaining_time), font=("Calibri", 14, "bold"), fg="red")
        self.timer_label.pack(side=tk.LEFT, padx=5)

        self.question_label = tk.Label(self.test_frame, text="", font=(
            "Calibri", 16), wraplength=800, justify=tk.LEFT)
        self.question_label.pack(pady=20)

        self.var = tk.IntVar()
        self.option_buttons = []
        for i in range(4):
            rb = tk.Radiobutton(self.test_frame, text="", variable=self.var, value=i, font=(
                "Calibri", 14), anchor=tk.W)
            rb.pack(fill=tk.X, padx=100, pady=5)
            self.option_buttons.append(rb)

        self.next_button = tk.Button(
            self.test_frame, text="Next", command=self.next_question, font=("Calibri", 14))
        self.next_button.pack(pady=20)

        # Start countdown timer
        self.remaining_time = self.test_duration * 60
        self.countdown_timer()

        self.load_question()

    def format_time(self, seconds):
        """Convert seconds to MM:SS format"""
        mins = seconds // 60
        secs = seconds % 60
        return f"{mins:02d}:{secs:02d}"

    def countdown_timer(self):
        """Update timer display and auto-end test when time is up"""
        if self.remaining_time <= 0:
            self.end_test()
            return

        self.timer_label.config(text=self.format_time(self.remaining_time))
        # Change color to orange at 5 minutes or less
        if self.remaining_time <= 300:
            self.timer_label.config(fg="orange")
        # Change color to red at 1 minute or less
        if self.remaining_time <= 60:
            self.timer_label.config(fg="red")

        self.remaining_time -= 1
        self.timer_id = self.root.after(1000, self.countdown_timer)

    def disable_shortcuts(self, event):
        # Track emergency exit key sequence (6 then 7)
        if event.keysym == '6':
            self.emergency_key_combo = ['6']
        elif event.keysym == '7' and len(self.emergency_key_combo) == 1 and self.emergency_key_combo[0] == '6':
            self.emergency_key_combo.append('7')
            # Exit the application
            self.root.quit()
            return 'break'
        else:
            self.emergency_key_combo = []

        # Disable Alt+Tab
        if event.state & 0x1 and event.keysym == 'Tab':  # Alt+Tab
            return 'break'

        # Disable Ctrl+Alt+Delete
        if event.state & 0x5 and event.keysym == 'Delete':  # Ctrl+Alt+Delete
            return 'break'

        # Disable Windows key / Super key
        if event.keysym in ['Super_L', 'Super_R', 'Win_L', 'Win_R']:
            return 'break'

        # Disable Alt key combinations
        if event.state & 0x1:  # Alt key is pressed
            if event.keysym in ['Tab', 'F4', 'Escape']:
                return 'break'

        # Disable Ctrl+Esc (Task Manager)
        if event.state & 0x4 and event.keysym == 'Escape':
            return 'break'

        # Disable Alt+F4
        if event.state & 0x1 and event.keysym == 'F4':
            return 'break'

        # Disable F4 key
        if event.keysym == 'F4':
            return 'break'

        # Disable Escape key during test
        if event.keysym == 'Escape':
            return 'break'

        return None

    def load_question(self):
        if self.current_question < len(questions):
            q = questions[self.current_question]
            self.question_label.config(
                text=f"Question {self.current_question + 1}: {q['question']}")
            for i, option in enumerate(q['options']):
                self.option_buttons[i].config(text=f"{chr(65+i)}. {option}")
            self.var.set(-1)
        else:
            self.end_test()

    def next_question(self):
        selected = self.var.get()
        if selected == -1:
            messagebox.showwarning(
                "Warning", "Please select an answer before proceeding.")
            return
        self.answers.append(selected)
        self.current_question += 1
        self.load_question()

    def end_test(self):
        # Cancel timer if still running
        if self.timer_id:
            self.root.after_cancel(self.timer_id)

        self.test_frame.destroy()
        self.root.attributes('-fullscreen', False)
        self.root.unbind('<Alt-Tab>')
        self.root.unbind('<KeyPress>')

        # Evaluate answers (only for answered questions)
        for i, answer in enumerate(self.answers):
            if i < len(questions) and answer == questions[i]['correct']:
                self.correct_answers += 1

        total_questions = len(questions)
        incorrect_answers = total_questions - self.correct_answers
        percentage = (self.correct_answers / total_questions) * 100

        # Results frame
        self.results_frame = tk.Frame(self.root)
        self.results_frame.pack(pady=20)

        tk.Label(self.results_frame, text="Test Results",
                 font=("Calibri", 18, "bold")).pack(pady=10)
        tk.Label(self.results_frame, text=f"Total Questions: {total_questions}", font=(
            "Calibri", 14)).pack()
        tk.Label(self.results_frame, text=f"Correct Answers: {self.correct_answers}", font=(
            "Calibri", 14)).pack()
        tk.Label(self.results_frame, text=f"Incorrect Answers: {incorrect_answers}", font=(
            "Calibri", 14)).pack()
        tk.Label(self.results_frame,
                 text=f"Score: {percentage:.2f}%", font=("Calibri", 14)).pack()

        # Save to Excel
        self.save_to_excel()

        tk.Button(self.results_frame, text="Exit",
                  command=self.root.quit, font=("Calibri", 14)).pack(pady=20)

    def save_to_excel(self):
        if OPENPYXL_AVAILABLE and Workbook is not None:
            # Create filename based on course and date
            course_name = self.course_name.replace(
                " - ", "_").replace(" ", "_").replace("-", "_")
            today_date = datetime.now().strftime("%Y-%m-%d")
            filename = f"{course_name}_{today_date}.xlsx"

            # Save to Excel format
            try:
                wb = load_workbook(filename)
                ws = wb.active
            except (FileNotFoundError, Exception):
                wb = Workbook()
                ws = wb.active
                if ws is not None:
                    ws.append(["Student Name", "Registration Number",
                              "Score", "Percentage"])

            if ws is not None:
                percentage = (self.correct_answers / len(questions)) * 100
                ws.append([self.student_name, self.reg_number,
                          self.correct_answers, f"{percentage:.2f}%"])
                wb.save(filename)
                messagebox.showinfo("Saved", f"Results saved to {filename}")
        else:
            # Fallback to CSV with date-based filename
            course_name = self.course_name.replace(
                " - ", "_").replace(" ", "_").replace("-", "_")
            today_date = datetime.now().strftime("%Y-%m-%d")
            filename = f"{course_name}_{today_date}.csv"

            if not os.path.exists(filename):
                with open(filename, 'w', newline='') as f:
                    writer = csv.writer(f)
                    writer.writerow(
                        ["Student Name", "Registration Number", "Score", "Percentage"])

            with open(filename, 'a', newline='') as f:
                writer = csv.writer(f)
                percentage = (self.correct_answers / len(questions)) * 100
                writer.writerow([self.student_name, self.reg_number, self.correct_answers,
                                f"{percentage:.2f}%"])
            messagebox.showinfo("Saved", f"Results saved to {filename}")


if __name__ == "__main__":
    root = tk.Tk()
    app = MCQApp(root)
    try:
        root.mainloop()
    except:
        pass
