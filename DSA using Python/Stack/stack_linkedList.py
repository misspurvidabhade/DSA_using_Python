'''Implementing Stack using Linked List'''

class Node:
    def __init__(self, value = None):
        self.value = value #store data
        self.next = None #store address
    
class LinkedList:
    def __init__(self):
        self.head = None
    
    def __iter__(self):
        curNode = self.head
        while curNode:
            yield curNode
            curNode = curNode.next
    
class Stack:
    def __init__(self):
        self.LinkedList = LinkedList()
    
    def __str__(self):
        value = [str(x.value) for x in self.LinkedList]
        return '\n'.join(value)

    def isEmpty(self):
        if self.LinkedList.head == None:
            return True
        else:
            return False
    
    def pop(self):
        self.LinkedList.head = self.LinkedList.head.next

    def peek(self):
        if self.isEmpty():
            print("Stack is Empty")
        else:
            value = self.LinkedList.head.value
            return value

    def push(self, value):
        node = Node(value)
        node.next = self.LinkedList.head
        self.LinkedList.head = node
    
customStack = Stack() #object of stack class
customStack.push(1)
customStack.push(2)
customStack.push(3)
print(customStack)
print("Display Top Value")
print(customStack.peek())
print("Pop top element")
print(customStack.pop())
print("Now check the stack again")
print(customStack)
# customStack.pop()
# customStack.pop()
