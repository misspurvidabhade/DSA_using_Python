''' Showing implementation of Stack with Size'''

# #Stack implementation with size 
# import sys
# class Stack:
#     def __init__(self):
#         n = int(input("Enter the size of stack: "))
#         self.myStack = [None]*n #creating stack
#  
#     def isFull(self):
#         if None not in self.myStack:
#             return True
#         else:
#             return False
# 
#     def push(self, value):
#         if self.isFull():
#             print("Stack is full")
#         else:
#             for i in range(len(self.myStack)):
#                 if self.mystack[i] is None:
#                     self.myStack[i] = value
#             print("Element pushed")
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

# ========================== OR ======================

# #Stack implementation with size 
# import sys
# class Stack:
#     def __init__(self, size):
#         self.stackSize = size
#         self.myStack = [] #creating stack
#  
#     def isFull(self):
#         if len(self.myStack) == self.stackSize:
#             return True
#         else:
#             return False
# 
#     def push(self, value):
#         if self.isFull():
#             print("Stack is full")
#         else:
#             self.myStack.append(value)
#             print("Element pushed")
# 
#     def isEmpty(self):
#         if self.myStack == []:
#             return True
#         else:
#             return False
# 
#     def pop(self):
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
# size = int(input("Enter the size of stack: "))
# obj = Stack(size)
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

