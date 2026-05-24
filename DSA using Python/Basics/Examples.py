'''Content
1. Comparing Variables
2. Break or Continue (What would be output).
3. Using zip function WAP to get an desired output 
'''

# #Break or Continue
# #What would be output.
# for i in range(1,5):
#     if i==3:
#         continue #or break
#     print(i)

# # Using zip function WAP to get an output like this
# # 1   5
# # 2   4
# # 4   2
# # 5   1
# #Using zip()
# for i,j in zip(range(1,6),range(5,0,-1)):
#         if i==3 and j==3:
#             continue
#         print(i," ",j)

# #Comparing address
# #When two variables have same values, they are stored at same address
# x = ['A','B','C']
# y = ['A','B','C']
# z = [1,2,3,4]
# print(x==y) #Anser in boolean
# print(x==z)
# print(x!=z)