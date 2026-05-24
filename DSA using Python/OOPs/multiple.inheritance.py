# class SubMarks:
#     math = int(input("Enter paper marks of math:"))
#     dbms = int(input("Enter paper marks of dbms:"))
#     c = int(input("Enter paper marks of c:"))
#     english = int(input("Enter paper marks of english:"))
# 
# class PractMarks:
#     cprac = int(input("Enter practical marks of C language:"))
# 
# class Result(SubMarks,PractMarks):
#     def total(self):
#         if self.math>=40 and self.dbms>=40 and self.c>=40 and self.english>=40 and self.cprac>=20:
#             print("Pass")
#         else:
#             print("Fail")

# obj = Result()
# obj.total()

#============================== OR ================================

#Not supported
class P1:
    def display():
            print("I am a First parent class.")

class P2:
    def display():
            print("I am a Second parent class.")

class C(P1,P2):
    def display1():
        print("I am a child class.")

obj = C()
obj.display()
obj.display1()