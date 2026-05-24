''' Contents
1. Collection Data Type : LIST
2. Changing value from list
3. Checking item in the list
4. Appending item in a list
5. Shifting item in a list by inserting new item at a particular position
6. Removing an item from a list
7. Cloning
8. Delete
    Deleting an item from list
    Deleting a list
9. Clearing item from list
10. Converting string into a list
11. Sorting
12. Same address for two different lists containing same data
13. Printing items in a list one by one
14. List compression
'''

#Collection Data Type : LIST
#mylist = ["prashant", "Ashish", "komal", "ankush", "Ashish", 77, "sandip", 60, 52,"prashant"]

# #Printing Mylist and its data
# print(mylist)
# print(type(mylist)) #<list>
# print(mylist[0]) #prashant
# print(mylist[1]) #Ashish
# print(mylist[2]) #komal
# print(mylist[-1]) #prashant
# print(mylist[2:5]) #2 is starting point, 5 is end point with -1 i.e. 4
# print(mylist[:5]) #n=5, n-1=4 
# print(mylist[1:]) #n=8, n-1=8-1=7 
# print(mylist[1:8:2]) #initialization:condition:increment

# #Changing value from list
# mylist[2]="Akshay"
# print(mylist)

# #Checking item in the list
# if "ankush" in mylist:
#     print("yes ankush is available")
# else:
#     print("not available")

# #Appending item in a list
# #append() and extend() both work same
# mylist.append("harsh") #listname.append(item)
# mylist.append('laxman')
# print(mylist)

# #Shifting item in a list by inserting new item at a particular position
# mylist.insert(3,"sanket") #listname.insert(position,item)
# print(mylist)

# #Removing an item from a list
# mylist.remove("sandip")
# print(mylist)

# #Cloning
# newlist = mylist.copy() #NewVariable=ExistingVariable.copy()
# print(newlist)

# #Delete
# list2 = [20,25.50,'prashant']
# del list2[2] #Deleting an item from a list
# #del list2 #Deleting a list
# print(list2)

# #Clearing item from list
# list2 = [50,25.50,'prashant']
# list2.clear()
# print(list2)
# #output : []

# #Converting string into a list
# name = 'prashant'
# print(name)
# myname = list(name) #typecasting
# print(myname) #['p', 'r', 'a', 's', 'h', 'a', 'n', 't'] output

# #Sorting
# mylist=[44,22,77,0,9,88]
# mylist.sort() #sorting by default ascending
# #mylist.sort(reverse=True) #sorting for descending order
# print(mylist)

# #Same address for two different lists containing same data
# mylist=[44,22,77,0,9,88]
# newlist = mylist
# print(id(mylist))
# print(id(newlist))

# #Printing items in a list one by one
# mylist=[44,22,77,0,9,88]
# for i in mylist:
#     print(i)

# #List compression
# val = [2**i for i in range(1,6)] #[calculations loop]
# print(val)

# #List compression
# s = [i*i for i in range(1,11)] #[calculations loop]
# print(s)