class Student:
    #by using class name we can access static method
    @staticmethod #decorator
    def get_personal_detail(firstname, lastname):
        print("your personal detail=",firstname,lastname)

    @staticmethod
    def contact_detail(mobile_no, roll_no):
        print("your roll number:",roll_no)
        print("your contact detail=",mobile_no)

Student.get_personal_detail("prashant","jha")
Student.contact_detail(9012345678, 1001)