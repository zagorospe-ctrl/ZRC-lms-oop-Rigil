class BatchGrader:
    def process_grades(self, assignment_list, student_profile):
        for assignment in assignment_list:
            assignment.get_details()
            score = assignment.grade_work()
            student_profile.add_points(score)

class Quiz:
    def get_details(self):
        print("Quiz: 10 questions")
    def grade_work(self):
        return 8

class Essay:
    def get_details(self):
        print("Essay: 500 words")
    def grade_work(self):
        return 15

class StudentProfile:
    def __init__(self):
        self.points = 0
    def add_points(self, score):
        self.points += score

student = StudentProfile()
BatchGrader().process_grades([Quiz(), Essay()], student)
print(student.points)  # 23