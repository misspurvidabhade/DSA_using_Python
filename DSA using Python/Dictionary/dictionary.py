'''Contents
1. Creation of a dictionary
2. accessing value using key
3. changing value at previous key
4. only print key
5. printing values with the help of key
6. Printing values and keys both
7. Adding new key and value pair
8. pop() remove pair by specific key name
9. sorting on the basis of keys
10. Dictionary compression/comprehension
'''

# mydict = {
#     101: "prashant", #this will be changed to ashish, duplicate key value gets replaced.
#     102: "ashish",
#     "103": "mohini",
#     "104": "trivani",
#     101: "ashish", #this duplicate will not be printed
#     104: "ashish" #it is duplicate but earlier it was written in " "
# }
# print(mydict)

# #accessing value using key
# a=mydict[102]
# print(a)

# #changing value at previous key
# mydict[102] = "peter"
# print(mydict)

# #only print key x=0,1
# for x in mydict: #by default it will access keys
#     print(x)

# #printing values with the help of key
# for x in mydict.values(): #values() to access values
#     print(x) 

# #Printing values and keys both
# for x,y in mydict.items():
#     print(x,y)

# #Adding new key and value pair
# mydict["mobile_no"] = 9012345678
# print(mydict)
# mydict["Department"] = "Management"
# print(mydict)

# #pop() remove pair by specific key name
# mydict.pop(101)
# print(mydict)

# #sorting on the basis of keys
# dict = {'c':97,  'a':96, 'b':98}
# for _ in sorted(dict): 
#     print(dict[_])

# #Dictionary compression
# squares = {x:x*x for x in range(1,6)}
# print(squares)

# #Dictionary compression/comprehension
# doubles = {x:2*x for x in range(1,6)}
# print(doubles)