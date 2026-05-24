'''Queue Implementation'''

import sys
class Queue:
    def __init__(self, size):
        self.queueSize = size
        self.myQueue = [] #creating stack
 
    def isFull(self):
        if len(self.myQueue) == self.queueSize:
            return True
        else:
            return False

    def EnQueue(self, value):
        if self.isFull():
            print("Queue is full")
        else:
            self.myQueue.append(value)
            print("Element added")

    def isEmpty(self):
        if self.myQueue == []:
            return True
        else:
            return False

    def DeQueue(self):
        if self.isEmpty():
            print('Queue is empty')
        else:
            self.myQueue.pop(0)
            print("Element removed")

    def peek(self): #will return first element in the queue
        if self.isEmpty():
            print("Queue is empty")
        else:
            print(self.myQueue[0])

    def deleteQueue(self):
        self.myQueue = None

    def display(self):
        print(self.myQueue)

size = int(input("Enter the size of Queue: "))
obj = Queue(size)
print('Queue has created')
while True:
    print('1. EnQueue Operation')
    print('2. DeQueue Operation')
    print('3. Peek Operation')
    print('4. Display Queue')
    print('5. Delete Queue')
    print('6. Exit')
    choice = int(input("Enter Your Choice : "))
    if choice == 1:
        value = int(input("Enter number to add: "))
        obj.EnQueue(value)
    elif choice == 2:
        obj.DeQueue()
    elif choice == 3:
        obj.peek()
    elif choice == 4:
        obj.display()
    elif choice == 5:
        obj.deleteQueue()
    elif choice == 6:
        sys.exit()
    else:
        print("Incorrect choice")