import sys

class Student:
    def __init__(self):
        print("Hello There!")
        print("Welcome to Student Management System.")
        self.students = [] # list to store all student records

    def add(self):
        sid = int(input("Enter Student ID: "))

        # check if ID already exists
        for s in self.students:
            if s['sid'] == sid:
                print("Student ID already exists!")
                return

        name = input("Enter Student's Name: ")
        roll = int(input("Enter Student's Roll Number: "))
        address = input("Enter Student's Address: ")

        student = {'sid': sid, 'name': name, 'roll': roll, 'address': address}
        self.students.append(student)
        print("Student added successfully!")

    def show(self):
        if len(self.students) == 0:
            print("No students found!")
            return

        print("\n--- Student List ---")
        for s in self.students:
            print("ID:", s['sid'])
            print("Name:", s['name'])
            print("Roll No:", s['roll'])
            print("Address:", s['address'])
            print("--------------------")

    def update(self):
        sid = int(input("Enter Student ID to update: "))

        for s in self.students:
            if s['sid'] == sid:
                print("Enter new details:")
                s['name'] = input("Enter Student's Name: ")
                s['roll'] = int(input("Enter Student's Roll Number: "))
                s['address'] = input("Enter Student's Address: ")
                print("Student updated successfully!")
                return

        print("Student ID not found!")

    def delete(self):
        sid = int(input("Enter Student ID to delete: "))

        for i in range(len(self.students)):
            if self.students[i]['sid'] == sid:
                del self.students[i]
                print("Student deleted successfully!")
                return

        print("Student ID not found!")

obj = Student()
while True:
    print()
    print('1. Add New Student')
    print('2. Show Student List')
    print('3. Update Student Information')
    print('4. Delete Student Record')
    print('5. Exit')
    choice = int(input("Enter Your Choice : "))

    if choice == 1:
        obj.add()
    elif choice == 2:
        obj.show()
    elif choice == 3:
        obj.update()
    elif choice == 4:
        obj.delete()
    elif choice == 5:
        print("Thank you for using SMS!")
        sys.exit()
    else:
        print("Incorrect choice")