'''Types of Variable
1. Instance Variable
    a. Example: Instance Variable
3. Static Variable
'''

# #1. Instance Variable
# class New:
#     def __init__(self):
#         self.a = 10
# 
# Obj1 = New()
# Obj2 = New()
# Obj3 = New()
# Obj1.a = 20
# print(Obj1.a)
# print(Obj2.a)
# print(Obj3.a)

# #Example: Instance Variable
# #for every object a separate copy of instance variable created but in case of static
# #variable only one ocpy will be created and it is accessible for every object of the
# #class
# 
# class College:
#     collegename = "Modern College" #static variable
#     def __init__(self):
#         self.studentname = "prashant" #instance variable
# 
# principal = College() #object
# teacher = College()
# accountant = College()
# 
# print("principal=", principal.collegename,".....",principal.studentname)
# print("teacher=", teacher.collegename,".....",teacher.studentname)
# print("accountant=", accountant.collegename,".....",accountant.studentname)
# College.collegename="HBD" #Second way to add static variable
# 
# principal.studentname = "prashant jha"
# 
# print("principal=", principal.collegename,"|",principal.studentname)
# print("teacher=", teacher.collegename,"|",teacher.studentname)
# print("accountant=", accountant.collegename,"|",accountant.studentname)

# #2. Static Variable
# #Static variable is shared by all the objects
# class New:
#     a=10
# 
#     def __init__(self):
#         self.name="prashant"
# 
# Obj1=New()
# Obj2=New()
# Obj3=New()
# print(New.a)
# New.a=50 #access using class name not object name
# print(New.a)