class CoursePortal:
    def __init__(self, course_name):
        self.course_name = course_name
        self.__is_locked = False

    def lock_portal(self):
        self.__is_locked = True
        print("Deadline passed. Portal locked")
            
    def accept_submission(self, student_name):
        if self.__is_locked:
            raise ValueError("Error: Deadline has passed. Submission rejected.")
        else:
            print(f"Submission accepted for {student_name}.")

portal = CoursePortal("Python 101")
portal.accept_submission("Maria")   # Submission accepted for Maria.

portal.lock_portal()                # Deadline passed. Portal locked.

try:
    portal.accept_submission("Juan")
except ValueError as e:
    print(e)           