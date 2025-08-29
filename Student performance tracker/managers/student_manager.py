class StudentManager:
    def __init__(self):
        self.students = []  # list of Student objects

    def add_student(self, student):
        self.students.append(student)

    def remove_student(self, student_id):
        for s in self.students:
            if s.student_id == student_id:
                self.students.remove(s)
                return True
        return False

    def list_students(self):
        return self.students

    def get_top_scorer(self, subject):
        top_student = None
        top_score = -1
        for s in self.students:
            if subject in s.scores and s.scores[subject] > top_score:
                top_score = s.scores[subject]
                top_student = s
        return top_student

    def get_department_average(self, department):
        total, count = 0, 0
        for s in self.students:
            if s.department.lower() == department.lower():
                for marks in s.scores.values():
                    total += marks
                    count += 1
        return total / count if count > 0 else 0
