#CREATE class name = Student
class Student:
    def __init__(self, student_id, student_name, email, grades=None, courses=None): #initialize attributes
        #STORING STUDENT DETAILS
        self.id_name = (student_id, student_name) # Store ang id at name sa isang tuple as per instruction sa student details
        self.email = email
        self.grades = grades if grades is not None else {}  # Initialize dictionary para sa grades(set na ng empty dictionary hindi provided ang input)
        self.courses = courses if courses is not None else set() # Initialize set para courses, then declare empty set na paglalagyan ng mga input for courses

    def __str__(self): #Method na gagamitin dahil need mag return ng formatted string ng student info
        if self.grades:  # kung may grades, join into string and ilu-loop, kung wala lagay "None"
            grades_str = ", ".join(f"{sub}:{score}" for sub, score in self.grades.items())
        else:
            grades_str = "None"
        if self.courses: # same logic para sa courses
            courses_str = ", ".join(self.courses)
        else:
            courses_str = "None"
            
        stud_id = self.id_name[0] #indexing as the first element of the tuple
        name = self.id_name[1] #pangalawang element ng tuple
        return ( # return formatted string of student info
            f"Student ID: {stud_id}\n"
            f"Name: {name}\n"
            f"Email: {self.email}\n"
            f"Courses: {courses_str}\n"
            f"Grades: {grades_str}"
        )

    #CHALLENGE: Calculate GPA (inside Student)
    def calculate_gpa(self):
        if not self.grades:  # kung walang grades, default GPA = 0
            return 0.0
            
        grade_letters = {} #empty dict na paglalagyan ng per-subject grades na naka GPA scale
        total_points = 0 #gagamitin para makuha overall numeric GPA

        for subject, score in self.grades.items(): #ite-iterate lahat ng subject–score pairs mula sa grades dictionary
         if score >= 90:
            grade_letters[subject] = "A" #assign both: letter = "A", points = 4.0
            total_points += 4.0
         elif score >= 80:
            grade_letters[subject] = "B"
            total_points += 3.0
         elif score >= 70:
            grade_letters[subject] = "C"
            total_points += 2.0
         elif score >= 60:
            grade_letters[subject] = "D"
            total_points += 1.0
        else:
            grade_letters[subject] = "F"
            total_points += 0.0

        avg_gpa = round(total_points / len(self.grades), 2) #Pagkatapos ng loop, i-compute ang average
        grades_str = ", ".join(f"{sub}: {grade}" for sub, grade in grade_letters.items()) #para maging string yung subject-letter pairs
        return {"Grades:" : grade_letters, "GPA:" : avg_gpa} #return and corresponding letter sa gpa

# Create class = StudentRecords
class StudentRecords:
    def __init__(self):
        self.students = []  # initialize empty list para i-store ang students
# Add_Student Function
    def add_student(self, student_id, student_name, email, grades=None, courses=None): # Add Student function 
        self.students.append(Student(student_id, student_name, email, grades, courses)) #bagong Student object gamit yung data, tapos idadagdag sa self.students na list
        return f"Student {student_name} added successfully." #confirmation message na naka-format string
# Update_Student Function
    def update_student(self, student_id, email=None, grades=None, courses=None): # function to update ang students info base sa kanyang student_id
        for student in self.students: #loop for all students, match dapat si student.id_name[0]) kay student_id
            if student.id_name[0] == student_id:  
                if email: #same logic sa mga conditions, if may bagong email/grade/course na ilalagay, maooverwrite yung dating nakainput 
                    student.email = email
                if grades:
                    student.grades.update(grades) #set
                if courses:
                    student.courses.update(courses) 
                return "Student updated successfully" #message na na-update ang infos successfully
        return "Student not found" #if walang match sa student_id, eto ang messgae na magdi-display
# Delete_Student Function
    def delete_student(self, student_id): #funtion para mag-delete ng student gamit ang ID
        for student in self.students: #Hahanapin sa list kung kanino naka-assign yung ID
            if student.id_name[0] == student_id:  
                self.students.remove(student)
                return "Student deleted successfully" #if nahanap sa list, tatanggalin sa students list and ire-return and message na to
        return "Student not found" #if failed mahanap or wala sa list, ay ito ang ire-return
# Enroll_Student Function
    def enroll_course(self, student_id, course): #function para magdagdag ng course sa isang student gamit pa rin ang ID
        for student in self.students: #find student 
            if student.id_name[0] == student_id:  
                student.courses.add(course) #if found, idagdag yung course gamit .add() kasi set siya
                return f"{student.id_name[1]} enrolled in {course}" #successful confirmation message
        return "Student not found" #error message if not found
# Search_Student Function
    def search_student(self, student_id): #function para mahanap student gamit ang student ID
        for student in self.students:
            if student.id_name[0] == student_id: 
                return str(student) #if found, babalik yung info niya in formatted string gawa ng __str__
        return "Student not found" #error message if not found
# CHALLENGE Search_By_Name Function, inside StudentRecords
    def search_by_name(self, name): #function to look for a student gamit ang partial name
        results = [] #empty list results para paglagyan ng matches
        for student in self.students:
            if name.lower() in student.id_name[1].lower():  #if yung name ay gagawing lowercase and part ng student name na lowercase din, 
                results.append(str(student)) #i-a-append yung student info sa results
        if results: #if may matches, pagsasamahin silang lahat into one string
            return "\n\n".join(results)  # gawing readable text, magkakaron ng blank line
        return "No matches found" #if walang match
# ADDITIONAL 
    def print_all_students(self): #Function to print lahat ng students
        for student in self.students:
            print(student) #tatawagin ang __str__ method
            print("GPA:", student.calculate_gpa()) #print GPA
            print() #blank line, more readable

    def print_student(self, student_id): #function to iprint a specific student gamit ID
        for student in self.students:
            if student.id_name[0] == student_id: #find muna if sino may same na ID
                print(student) #if found, print buong info and GPA
                print("GPA:", student.calculate_gpa())
                print()
#EXECUTION
if __name__ == "__main__": #Entry Point
   rec = StudentRecords() #gawa ng new StudentRecords object that will hold lahat ng students

# Add students
print(rec.add_student(25, "Cassandra Casapao", "cAsS@example.com", {"MaPEH": 93, "English": 94}, {"IT211"}))
print(rec.add_student(27, "Rica May Alcaraz", "miguel@example.com", {"Filipino": 99, "Science": 81}))

# Show all students
rec.print_all_students() #print lahat ng info + GPA ng students

# print info and GPA individually
print("\nGPA Results")
rec.print_student(25)
rec.print_student(27)

# Search by partial name
print("\nSearch Results")
print(rec.search_by_name("alca"))
print(rec.search_by_name("apa"))
print(rec.search_by_name("sand"))


