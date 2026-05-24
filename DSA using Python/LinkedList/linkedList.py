'''Implementatio of Linked List'''

# class Node:
#     def __init__(self, data):
#         self.data = data
#         self.next = None
# 
# class Linkedlist:
#     def __init__(self):
#         self.head = None
# 
# linkedlist = Linkedlist()
# 
# linkedlist.head = Node(5)
# second = Node(10)
# third = Node(15)
# fourth = Node(20)
# 
# #Connecting nodes
# linkedlist.head.next = second
# second.next = third
# third.next = fourth
# 
# #display linkedlist
# while linkedlist.head != None:
#     print(linkedlist.head.data, "|",linkedlist.head.next,"->",end=" ")
#     linkedlist.head = linkedlist.head.next

#============================================================================

import sys
class Node:
    def __init__(self, data):
        self.data = data #instance variable
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None
        self.tail = None

    def addNode(self, value):
        self.node = Node(value)
        if self.head is None:
            self.head = self.node
            self.tail = self.node
        else:
            self.tail.next = self.node
            self.tail = self.node
    
    def addNodeBeginning(self, value):
        self.node = Node(value)
        if self.head is None:
            self.head = self.node
            self.tail = self.node
        else:
            self.node.next = self.head
            self.head = self.node

    def addNodeBetween(self, value, index):
        self.node = Node(value)
        if self.head is None:
            self.head = self.node
            self.tail = self.node
            return
        elif index == 0:
            self.node.next = self.head
            self.head = self.node
        else:
            temp = self.head
            for _ in range(index - 1):
                if temp.next is None:
                    break
                temp = temp.next
            self.node.next = temp.next
            temp.next = self.node
    
    def addNodeEnd(self, value):
        self.node = Node(value)
        if self.head is None:
            self.head = self.node
            self.tail = self.node
        else:
            self.tail.next = self.node
            self.tail = self.node

    def displayNode(self):
        temp = self.head
        while temp is not None:
            print(self.head.data,"|",self.head.next,"->",end=" ")
            self.head = self.head.next


if __name__ == '__main__':
    object = LinkedList() #linked list object created
    #Menu driven options
    while True:
        print('\n1. Add Node to Linkedlist')
        print('2. Add Node in Beginning')
        print('3. Add Node in Between')
        print('4. Add Node at the End')
        print('5. Display Linkedlist')
        print('6. Exit')
        ch = int(input('Enter your choice:'))
        if ch == 1:
            value = int(input('Enter value for node: '))
            object.addNode(value)
            print('Node added successfully in single Linkedlist.')
        elif ch == 2:
            value = int(input('Enter value for node: '))
            object.addNodeBeginning(value)
            print('Node added successfully at Beginning in single Linkedlist.')
        elif ch == 3:
            index = int(input("Enter the position to insert the node: "))
            value = int(input('Enter value for node: '))
            object.addNodeBetween(value,index)
            print('Node added successfully in between in single Linkedlist.')
        elif ch == 4:
            value = int(input('Enter value for node: '))
            object.addNodeEnd(value)
            print('Node added successfully at the End in single Linkedlist.')
        elif ch == 5:
            object.displayNode()
        elif ch == 6:
            sys.exit()
        else:
            print("Incorrect choice")