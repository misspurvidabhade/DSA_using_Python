'''Showing Stack implementation without defined size (dynamic)'''

# #Stack implementation without size
# import sys
# class Stack:
#     def __init__(self):
#         self.myStack = [] #creating stack
#  
#     def push(self, value):
#         self.myStack.append(value)
#         print("Element pushed")
# 
#     def isEmpty(self):
#         if self.myStack == []:
#             return True
#         else:
#             return False
# 
#     def pop(self):
#         # if self.myStack == []:
#         #     print("Underflow")
#         #else:
#         #     self.myStack.pop()
#         #     print("Element popped")
#         if self.isEmpty():
#             print('Stack is empty')
#         else:
#             self.myStack.pop()
#             print("Element removed")
# 
#     def peek(self):
#         if self.isEmpty():
#             print("Stack is empty")
#         else:
#             print(self.myStack[-1])
# 
#     def deleteStack(self):
#         self.myStack = None
# 
#     def display(self):
#         print(self.myStack)
# 
# obj = Stack()
# print('Stack has created')
# while True:
#     print('1. Push Operation')
#     print('2. Pop Operation')
#     print('3. Peek Operation')
#     print('4. Display Stack')
#     print('5. Delete Stack')
#     print('6. Exit')
#     choice = int(input("Enter Your Choice : "))
#     if choice == 1:
#         value = int(input("Enter value to push in stack: "))
#         obj.push(value)
#     elif choice == 2:
#         obj.pop()
#     elif choice == 3:
#         obj.peek()
#     elif choice == 4:
#         obj.display()
#     elif choice == 5:
#         obj.deleteStack()
#     elif choice == 6:
#         sys.exit()
#     else:
#         print("Incorrect choice")
         