#class name = Student
class Student:
    #initialize attributes
    def __init__(self, student_id, student_name, email, grades=None, courses=None):
     # Store ang id at name sa isang tuple as per student details
        self.id_name = (student_id, student_name)
        self.email = email
    # Initialize dictionary para sa grades(set na ng empty dictionary, avoiding None)
        self.grades = grades if grades is not None else {}
     # Initialize set para courses (laging iiwasan ang None), then declare empty set na paglalagyan ng mga input for courses
        self.courses = courses if courses is not None else set()

    def __str__(self):
    #magreReturn ng formatted string ng student info
        stud_id, name = self.id_name  # i-unpack ang tuple (id, name)

        # ifoformat ang courses
        courses_str = ", ".join(self.courses) if self.courses else "None"

        # grades ay need din iformat
        grades_str = ", ".join(f"{sub}: {score}" for sub, score in self.grades.items()) if self.grades else "None"

        #
        return (
            f"Student ID: {stud_id}\n"
            f"Name: {name}\n"
            f"Email: {self.email}\n"
            f"Courses: {courses_str}\n"
            f"Grades: {grades_str}"
        )
