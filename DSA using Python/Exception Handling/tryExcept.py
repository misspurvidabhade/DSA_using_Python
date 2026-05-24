'''Content
1. Try and Except Block working
2. Multiple Except blocks with single try block
3. Try block with Else block and Finally block
4. Multiple exceptions in single except block
'''

# #Try and Except Block working
# a = int(input("Enter first number:"))
# b = int(input("Enter second number:"))
# try:
#     print(a/b)
# except:
#     print("Can't devide by zero")

# #Multiple Except blocks with single try block
# try:
#     a = int(input("Enter first number:"))
#     b = int(input("Enter second number:"))
#     print(a/b)
# except ZeroDivisionError:
#     print("Can't devide by zero")
# except ValueError:
#     print("Enter only integer value")
# except: #default except block
#     print("Error")

# #Try block with Else block and Finally block
# try:
#     a = int(input("Enter first number:"))
#     b = int(input("Enter second number:"))
#     print(a/b)
# except ZeroDivisionError:
#     print("Can't devide by zero")
# except ValueError:
#     print("Enter only integer value")
# else: #like finally block
#     print("Everything is Ok")
# finally:
#     print("I am always executed")

# #Multiple exceptions in single except block
# try:
#     a = int(input("Enter first number:"))
#     b = int(input("Enter second number:"))
#     print(a/b)
# except (ZeroDivisionError, ValueError) as msg:
#     print(msg)
    