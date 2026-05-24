'''Content
1. to 5. Guess the output of the given code
6. Addition of values in a dictionary
7. Remove All Elements from a Dictionary
8. Sort Dictionary by key or value
9. Write a program to accept student name and marks from the keyboard
    and create a dictionary. Also display student marks by taking student name
10. duplicate_frequency_dictionary
'''

# a = {(1,2):1,(2,3):2,(4,5):3}
# print(a[4,5])
# #a.Key Error, b.1, c.{(2,3):2}, d.{(1,2):1}

# a = {'a':1,'b':2,'c':3}
# print(a['a','b'])
# #a.Key Error, b.[1,2], c.{'a':1,'b':2}, d.(1,2)

# arr = {}
# arr[1]=1
# arr['1']=2
# arr[1]+=1
# print(arr)
# sum=0
# for k in arr:
#     sum+=arr[k]
# print(sum)
# #a.1, b.2, c.3, d.4(correct)

# my_dict = {}
# my_dict[1] = 1
# my_dict['1']=2
# my_dict[1.0]=4
# print(my_dict)
# sum = 0
# for k in my_dict:
#     sum += my_dict[k]
# print(sum)
# #a.7, b.Syntax error, c.3, d.6(correct)

# box = {}
# jars = {}
# crates = {}
# box['biscuit']=1
# box['cake']=3
# jars['jam']=4
# crates['box']=box
# crates['jars']=jars
# print(len(crates[box]))
# #a.1, b.3, c.4, d.TypeError(correct)

# #Addition of values in a dictionary
# my_dict = {}
# my_dict[(1,2,4)] = 8
# my_dict[(4,2,1)] = 10
# my_dict[(1,2)] = 12
# sum = 0
# for k in my_dict:
#     sum += my_dict[k] #addition of values
# print(sum)
# print(my_dict)

# #7. Remove All Elements from a Dictionary
# #i/p={"A":1, "B":2, "C":3}
# mydict = { e
#     "A":1,
#     "B":2,
#     "C":3
# }
# print(mydict)
# for key in list(mydict.keys()):
#     mydict.pop(key)
# print("After removing all element:")
# print(mydict)

# #8. Sort Dictionary by key or value
# #o/p = "C":3,"B":2,"A":1
# mydict = {
#     "A":1,
#     "C":3,
#     "B":2
# }
# sorted_dict = dict(sorted(mydict.items(), reverse=True))
# print(sorted_dict)
# #====================== OR =====================
# mydict = {
#     "A":1,
#     "C":3,
#     "B":2
# }
# keys = list(mydict.keys())
# n = len(keys)
# for i in range(n):
#     for j in range(i + 1, n):
#         if keys[i] < keys[j]:
#             keys[i], keys[j] = keys[j], keys[i]
# print("{", end=" ")
# for key in keys:
#     print(f'"{key}":{mydict[key]}', end=" ")
# print("}")

# #Write a program to accept student name and marks from the keyboard
# #and create a dictionary. Also display student marks by taking student name
# n = int(input("Enter the number of students: "))
# d = {}
# for i in range(n):
#     name = input("Enter Student Name: ")
#     marks = int(input("Enter Student Marks: "))
#     d[name]=marks
# while True:
#     name = input("Enter Student name to get marks: ")
#     marks = d.get(name, -1)
#     if marks == -1:
#         print("Student Not Found")
#     else:
#         print("The marks of ",name," are ",marks)
#     option = input("Do you want to find another student marks[Yes|No] : ")
#     if option == "No":
#         break
# print("Thanks for using our application.")

# #duplicate_frequency_dictionary
# mylist = [5,7,2,3,7,8,2,3,3]
# newdict = {}
# for i in range(len(mylist)):
#     count = 0
#     key = mylist[i]
#     j = 1
#     while j<len(mylist):
#         if key == mylist[j]:
#             count += 1
#             j = j+1
#     if count > 1:
#         newdict[key] = count
# max = newdict
# print(max)