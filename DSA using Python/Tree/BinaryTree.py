'''Program showing
1. Insertion of Node
2. PreOrder Traversal
3. InOrder Traversal
4. PostOrder Traversal
5. Searching a Node
in a Binary Tree
'''

class BSTNode:
    def __init__(self, data):
        self.data = data
        self.leftChild = None
        self.rightChild = None

    def insertNode(self, rootNode, nodeValue):
        if rootNode.data == None:
            rootNode.data = nodeValue
        elif nodeValue <= rootNode.data:
            if rootNode.leftChild == None:
                rootNode.leftChild = BSTNode(nodeValue)
            else:
                self.insertNode(rootNode.leftChild, nodeValue)
        else:
            if rootNode.rightChild == None:
                rootNode.rightChild = BSTNode(nodeValue)
            else:
                self.insertNode(rootNode.rightChild, nodeValue)

    def preOrderTraversal(self,rootNode):
        if not rootNode:
            return
        print(rootNode.data, end = " ")
        self.preOrderTraversal(rootNode.leftChild)
        self.preOrderTraversal(rootNode.rightChild)
    
    def inOrderTraversal(self,rootNode):
        if not rootNode:
            return
        self.preOrderTraversal(rootNode.leftChild)
        print(rootNode.data, end=" ")
        self.preOrderTraversal(rootNode.rightChild)
    
    def postOrderTraversal(self,rootNode):
        if not rootNode:
            return
        self.postOrderTraversal(rootNode.leftChild)
        self.postOrderTraversal(rootNode.rightChild)
        print(rootNode.data, end=" ")

    def searchNode(self, rootNode, nodeValue):
        if rootNode == None:
            print("The value is not found")
            return False
        elif rootNode.data == nodeValue:
            print("The value is found ")
            return True
        elif nodeValue < rootNode.data:
            return self.searchNode(rootNode.leftChild, nodeValue)
        else:
            return self.searchNode(rootNode.rightChild, nodeValue)
            

newBST = BSTNode(None)
newBST.insertNode(newBST, 70)
newBST.insertNode(newBST, 50) 
newBST.insertNode(newBST, 90) 
newBST.insertNode(newBST, 30)
newBST.insertNode(newBST, 60)
newBST.insertNode(newBST, 80)
newBST.insertNode(newBST, 100)
newBST.insertNode(newBST, 20)
newBST.insertNode(newBST, 40)
newBST.insertNode(newBST, 10)

print("PreOrderTraversal:")
newBST.preOrderTraversal(newBST)
print("\nInOrderTraversal:")
newBST.inOrderTraversal(newBST)
print("\nPostOrderTraversal:")
newBST.postOrderTraversal(newBST)
check = int(input("\nEnter a value to check:"))
newBST.searchNode(newBST, check)