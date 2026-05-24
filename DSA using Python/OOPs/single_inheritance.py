#Single Level Inheritance
class College: #parent class
    def college_name(self): #member function
        print("Modern College")

class Student(College): #child class
    def student_info(self): #member function
        print("Name: Purvi Dabhade")
        print("Branch: MCA")

obj = Student() # object of child class
obj.college_name()
obj.student_info()