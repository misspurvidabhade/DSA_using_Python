#Multi-Level Inheritance
class College: #parent class
    def college_name(self): #member function
        print("Modern College")

class Student(College): #child class
    def student_info(self): #member function
        print("Name: Purvi Dabhade")
        print("Branch: MCA")

class Exam(Student): #child class
    def subject(self):
        print("Subject1: DBMS")
        print("Subject2: Mathematics")
        print("Subject3: C-language")
obj = Exam() # object of child class
obj.college_name()
obj.student_info()
obj.subject()