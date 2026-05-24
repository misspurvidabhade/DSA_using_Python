'''Regular Expressions
1. Example counting the number of matching found in a given paragraph
2. Example counting the number of matching found in a given string
3. Searching data in a input
'''

# #Example counting the number of matching found in a given paragraph
# import re #re module for performing all the regular expression based operation
# count = 0 #to count the number of matching found
# pattern = re.compile("function") #string converts into bytecode
# #print(pattern)
# 
# matcher = pattern.finditer("A function in python is defined by a def statement. Python" \
# "The general syntax looks like this: def function-name (Parameter list): statements," \
# "i.e. the function body. The parameter python list consists of none or more parameters.")
# 
# for i in matcher:
#     count += 1
#     print(i.start(),"...",i.end(),"...",i.group())
# print("The number of occurrences:",count)

# #Example counting the number of matching found in a given string
# import re
# count = 0
# matcher = re.finditer("Hi","HiHiHiHi")
# for i in matcher:
#     count += 1
#     print(i.start(),"...",i.end(),"...",i.group())
# print("The number occurrences:",count)

# #Searching data in a input
# import re
# obj = input("Enter any character:")
# objmatch = re.finditer(obj,"a7b @k9z")
# #print(objmatch)
# for match in objmatch:
#     print(match.start(),"...",match.end(),"...",match.group())