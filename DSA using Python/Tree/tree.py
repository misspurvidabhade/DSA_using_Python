'''Tree Implementation with Example'''

# class Tree:
#     def __init__ (self, data):
#         self.data = data
#         self.child = []
# 
#     def __str__(self, level=0):
#         ret = " " * level + str(self.data) + "\n"
#         for ch in self.child:
#             ret += ch.__str__(level+1)
#         return ret
# 
#     def addChild(self, object):
#         self.child.append(object)
#         print("Tree node added")
# 
# rootNode = Tree("Drinks")
# Hot = Tree("Hot")
# Cold = Tree("Cold")
# Tea = Tree("Tea")
# Coffee = Tree("Coffee")
# Nonalcoholic = Tree("Non Alcoholic")
# Alcoholic = Tree("Alcoholic")
# 
# rootNode.addChild(Hot)
# rootNode.addChild(Cold)
# Hot.addChild(Tea)
# Hot.addChild(Coffee)
# Cold.addChild(Nonalcoholic)
# Cold.addChild(Alcoholic)
# 
# print(rootNode)

# #Example
# class Tree:
#     def __init__ (self, data):
#         self.data = data
#         self.child = []
# 
#     def __str__(self, level=0):
#         ret = " " * level + str(self.data) + "\n"
#         for ch in self.child:
#             ret += ch.__str__(level+1)
#         return ret
# 
#     def addChild(self, object):
#         self.child.append(object)
#         print("Tree node added")
# 
# rootNode = Tree("N1")
# n2 = Tree("N2")
# n3 = Tree("N3")
# n4 = Tree("N4")
# n5 = Tree("N5")
# n6 = Tree("N6")
# n7 = Tree("N7")
# n8 = Tree("N8")
# 
# rootNode.addChild(n2)
# rootNode.addChild(n3)
# n2.addChild(n4)
# n2.addChild(n5)
# n3.addChild(n6)
# n4.addChild(n7)
# n4.addChild(n8)
# 
# print(rootNode)