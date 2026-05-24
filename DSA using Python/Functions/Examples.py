'''Content
1. returning multiple value at a time
2. Modularity Approach in function
'''

# #Objective : return multiple value at a time
# def arithmetic():
#     a = int(input("Enter value of a: "))
#     b = int(input("Enter value of b: "))
#     sum = a+b
#     sub = a-b
#     mul = a*b
#     div = a/b
#     return sum,sub,mul,div #will return values in tuple
# print(arithmetic()) #execution starts from here
# result = arithmetic()
# print("Arithmetic = ",result)

# #Modularity Approach in function
# import sys
# def add():
#     a = int(input("Enter value of A: "))
#     b = int(input("Enter value of B: "))
#     print(a+b)
# 
# def sub():
#     a = int(input("Enter value of A: "))
#     b = int(input("Enter value of B: "))
#     print(a-b)
# 
# def mul():
#     a = int(input("Enter value of A: "))
#     b = int(input("Enter value of B: "))
#     print(a*b)
# 
# def div():
#     a = int(input("Enter value of A: "))
#     b = int(input("Enter value of B: "))
#     print(a/b)
# 
# while True:
#     print("1. Addition")
#     print("2. Subtion")
#     print("3. Multiplication")
#     print("4. Division")
#     print("5. Exit")
#     choice = int(input("Enter your choice: "))
#     if choice == 1:
#         add()
#     elif choice == 2:
#         sub()
#     elif choice == 3:
#         mul()0
#     elif choice == 4:
#         div()
#     elif choice == 5:
#         sys.exit() #exit() belongs to sys module


