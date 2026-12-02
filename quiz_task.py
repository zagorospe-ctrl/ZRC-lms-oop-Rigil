from base_task import AcademicTask

class Quiz(AcademicTask):
    def __init__(self, title, max_points, total_questions):
        super().__init__(title, max_points)
        self.__total_questions = total_questions
        self.correct_answers = 0

    def grade_work(self):
        self.is_graded = True
        n = (self.correct_answers/self.__total_questions) * self.max_points
        return n

    def submit_work(self, correct_answers):
        self.correct_answers = correct_answers
        print(f"Quiz submitted: {self.title}")

    def get_details(self):
        print(f"[QUIZ] {self.title} - Max Points: {self.max_points}")
        print(f"Total Questions: {self.__total_questions}")



quiz = Quiz("Python OOP Quiz", 50, 10)

quiz.get_details()
quiz.submit_work(8)
score = quiz.grade_work()

print(f"Score: {score}")
print(f"Is graded: {quiz.is_graded}")

    
