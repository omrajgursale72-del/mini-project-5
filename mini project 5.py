import tkinter as tk
from tkinter import messagebox

# ---------------- QUIZ QUESTIONS ----------------

questions = [
    {
        "question": "Which language is mainly used in AI and ML?",
        "options": ["HTML", "Python", "CSS", "PHP"],
        "answer": "Python"
    },
    {
        "question": "What does AI stand for?",
        "options": [
            "Artificial Intelligence",
            "Automatic Internet",
            "Advanced Information",
            "Artificial Internet"
        ],
        "answer": "Artificial Intelligence"
    },
    {
        "question": "Which keyword defines a function in Python?",
        "options": ["func", "define", "def", "function"],
        "answer": "def"
    },
    {
        "question": "Which symbol is used for comments in Python?",
        "options": ["//", "#", "/*", "$"],
        "answer": "#"
    },
    {
        "question": "Which data type stores True or False?",
        "options": ["String", "Integer", "Boolean", "Float"],
        "answer": "Boolean"
    },
    {
        "question": "Which function displays output in Python?",
        "options": ["input()", "print()", "show()", "display()"],
        "answer": "print()"
    },
    {
        "question": "Which library is commonly used for data analysis?",
        "options": ["Pandas", "Tkinter", "Turtle", "Random"],
        "answer": "Pandas"
    },
    {
        "question": "What is the result of 5 + 3 in Python?",
        "options": ["6", "7", "8", "9"],
        "answer": "8"
    },
    {
        "question": "Which keyword is used for a loop?",
        "options": ["repeat", "for", "loop", "iterate"],
        "answer": "for"
    },
    {
        "question": "What does ML stand for?",
        "options": [
            "Machine Learning",
            "Modern Language",
            "Multiple Logic",
            "Mathematics Lab"
        ],
        "answer": "Machine Learning"
    }
]

# ---------------- MAIN APPLICATION ----------------
class QuizApplication:
    def __init__(self, root):
        self.root = root
        self.root.title("Quiz Master")
        self.root.geometry("750x550")
        self.root.configure(bg="#172554")
        self.root.resizable(False, False)
        self.current_question = 0
        self.score = 0
        self.selected_answer = tk.StringVar()
        self.show_home()
    # ---------------- CLEAR SCREEN ----------------
    def clear_screen(self):
        for widget in self.root.winfo_children():
            widget.destroy()
    # ---------------- HOME SCREEN ----------------
    def show_home(self):
        self.clear_screen()
        title = tk.Label(
            self.root,
            text="QUIZ MASTER",
            font=("Arial", 32, "bold"),
            fg="white",
            bg="#172554")
        title.pack(pady=60)
        subtitle = tk.Label(
            self.root,
            text="Test Your Knowledge",
            font=("Arial", 18),
            fg="#93C5FD",
            bg="#172554")
        subtitle.pack(pady=10)
        start_button = tk.Button(
            self.root,
            text="START QUIZ",
            font=("Arial", 16, "bold"),
            bg="#2563EB",
            fg="white",
            width=18,
            height=2,
            command=self.start_quiz)
        start_button.pack(pady=50)
        info = tk.Label(
            self.root,
            text="10 Questions | Multiple Choice",
            font=("Arial", 12),
            fg="white",
            bg="#172554")
        info.pack()
    # ---------------- START QUIZ ----------------
    def start_quiz(self):
        self.current_question = 0
        self.score = 0
        self.show_question()
    # ---------------- DISPLAY QUESTION ----------------
    def show_question(self):
        self.clear_screen()
        self.selected_answer.set("")
        question_data = questions[self.current_question]
        heading = tk.Label(
            self.root,
            text="QUIZ MASTER",
            font=("Arial", 24, "bold"),
            fg="white",
            bg="#172554" )
        heading.pack(pady=20)
        progress = tk.Label(
            self.root,
            text=f"Question {self.current_question + 1} / {len(questions)}",
            font=("Arial", 13),
            fg="#93C5FD",
            bg="#172554")
        progress.pack(pady=10)
        score_label = tk.Label(
            self.root,
            text=f"Current Score: {self.score}",
            font=("Arial", 12),
            fg="white",
            bg="#172554")
        score_label.pack()
        question_label = tk.Label(
            self.root,
            text=question_data["question"],
            font=("Arial", 17, "bold"),
            fg="white",
            bg="#172554",
            wraplength=650 )
        question_label.pack(pady=35)
        # Answer options=
        for option in question_data["options"]:
            radio = tk.Radiobutton(
                self.root,
                text=option,
                variable=self.selected_answer,
                value=option,
                font=("Arial", 14),
                fg="white",
                bg="#172554",
                activebackground="#172554",
                activeforeground="white",
                selectcolor="#1E3A8A",
                anchor="w",
                width=30)
            radio.pack(pady=8)
        next_button = tk.Button(
            self.root,
            text="NEXT QUESTION",
            font=("Arial", 13, "bold"),
            bg="#16A34A",
            fg="white",
            width=20,
            height=2,
            command=self.check_answer )
        next_button.pack(pady=30)
    # ---------------- CHECK ANSWER ----------------
    def check_answer(self):
        selected = self.selected_answer.get()
        if not selected:
            messagebox.showwarning(
                "No Answer",
                "Please select an answer first!" )
            return
        correct_answer = questions[
            self.current_question
        ]["answer"]
        if selected == correct_answer:
            self.score += 1
        self.current_question += 1
        if self.current_question < len(questions):
            self.show_question()
        else:
            self.show_result()
    # ---------------- RESULT SCREEN ----------------
    def show_result(self):
        self.clear_screen()
        percentage = (self.score / len(questions)) * 100
        title = tk.Label(
            self.root,
            text="QUIZ COMPLETED!",
            font=("Arial", 28, "bold"),
            fg="white",
            bg="#172554" )
        title.pack(pady=50)
        result = tk.Label(
            self.root,
            text=f"Your Score: {self.score}/{len(questions)}",
            font=("Arial", 24, "bold"),
            fg="#93C5FD",
            bg="#172554" )
        result.pack(pady=15)
        percentage_label = tk.Label(
            self.root,
            text=f"Percentage: {percentage:.1f}%",
            font=("Arial", 18),
            fg="white",
            bg="#172554" )
        percentage_label.pack(pady=10)
        if percentage >= 80:
            performance = "Excellent Performance!"
        elif percentage >= 60:
            performance = "Good Job!"
        elif percentage >= 40:
            performance = "Keep Practicing!"
        else:
            performance = "Don't Give Up!"
        feedback = tk.Label(
            self.root,
            text=performance,
            font=("Arial", 18, "bold"),
            fg="#FACC15",
            bg="#172554")
        feedback.pack(pady=20)
        restart_button = tk.Button(
            self.root,
            text="RESTART QUIZ",
            font=("Arial", 14, "bold"),
            bg="#2563EB",
            fg="white",
            width=18,
            height=2,
            command=self.start_quiz )
        restart_button.pack(pady=15)
        exit_button = tk.Button(
            self.root,
            text="EXIT",
            font=("Arial", 12, "bold"),
            bg="#DC2626",
            fg="white",
            width=18,
            command=self.root.destroy)
        exit_button.pack(pady=5)
# ---------------- RUN APPLICATION ----------------
if __name__ == "__main__":
    root = tk.Tk()
    app = QuizApplication(root)
    root.mainloop()