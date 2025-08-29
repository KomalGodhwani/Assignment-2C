class Student:
    def __init__(self, student_id, name, department):
        self.student_id = student_id
        self.name = name
        self.department = department
        self.scores = {}  # subject -> marks

    def add_score(self, subject, marks):
        self.scores[subject] = marks

    def __str__(self):
        if self.scores:
            scores_str = ", ".join([f"{sub}={marks}" for sub, marks in self.scores.items()])
        else:
            scores_str = "None"
        return f"ID: {self.student_id}, Name: {self.name}, Dept: {self.department}, Scores: {scores_str}"
