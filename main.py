from student import StudentProfile
from portal import CoursePortal
from quiz_task import Quiz
from essay_task import Essay
from auto_grader import BatchGrader

student = StudentProfile("Joe", "001")
print(student.get_current_score)


portal = CoursePortal("CS3")
portal.accept_submission(student.student_name)


q1 = Quiz("Q1", 50, 50)
q2 = Quiz("Q2", 100, 50)
essay1 = Essay("Essay1", 10, 40)   # reaches minimum
essay2 = Essay("Essay2", 20, 50)   # doesn't reach minimum

q1.submit_work(45)
q2.submit_work(40)
essay1.submit_work(49)
essay2.submit_work(35)

mixed = [q1, q2, essay1, essay2]


grader = BatchGrader()
grader.process_grades(mixed, student)

portal.lock_portal()
student.add_points(-5) #Expected ValueError
portal.accept_submission(student.student_name) #Expected ValueError
