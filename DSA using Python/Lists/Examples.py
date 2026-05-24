'''Contents
1. Move the zero in last
2. Find the second largest element in an array.
3. What would be output for given code
4. What would be output for given code
5. What would be output for given code
6. What would be output for given code
7. What would be output for given code
8. Find the common elements in three arrays.
9. Write a program to calculate and return the sum of distances
    between the adjacent numbers in an array of positive integers
10. Find All Duplicates in a List
11. Remove leading zero from list of integers
12. Find the First Missing Positive Integer
13. Find the Smallest Missing Positive Integer
14. Finding Row wise max value in a 2D list
'''

# #Q1. Move the zero in last
# #i/p=[0,1,4,0,2,5] o/p=[1,4,2,5,0,0]
# list1=[0,1,4,0,2,5]
# for i in list1:
#     if i==0:
#         list1.remove(i)
#         list1.append(i)
# print(list1)

# #Q2. Find the second largest element in an array.
# #i/p=[7,3,9,2,8] o/p=8
# list1=[7,3,9,2,8]
# list1.sort()
# print(list1[-2])

# #Q3. What would be output
# a=[1,2,3,4,5,6,7,8,9]
# a[::2]=10,20,30,40,50,60
# print(a)

# #Q4. What would be output
# a=[1,2,3,4,5]
# print(a[3:0:-1])
# #a. syntax error, b. [4,3,20], c. [4,3], d. [4,3,2,1]

# #Q5. What would be output
# arr=[[1,2,3,4],
#      [4,5,6,7],
#      [8,9,10,11],
#      [12,13,14,15]]
# for i in range(0,4):
#     print(arr[i].pop())
# #a. 1 2 3 4, b. 1 4 8 12, c. 4 7 11 15, d. 12 13 14 15

# #Q6. What would be output
# arr = [1,2,3,4,5,6]
# for i in range(1,6):
#     arr[i-1] = arr[i]
# for i in range(0,6):
#     print(arr[i],end=" ")
# #a.1 2 3 4 5 6, b.2 3 4 5 6 1, c.1 1 2 3 4 5, d.2 3 4 5 6 6

# #Q7. What would be output
# fruit_list1 = ['Apple', 'Berry', 'Cherry', 'Papaya']
# fruit_list2 = fruit_list1
# fruit_list3 = fruit_list1[:]
# fruit_list2[0] = 'Guava'
# fruit_list3[1] = 'Kiwi'
# 
# sum = 0
# for ls in (fruit_list1, fruit_list2, fruit_list3):
#     if ls[0] == 'Guava':
#         sum += 1
#     if ls[1] == 'Kiwi':
#         sum += 20
# print(sum)
# #a.22, b.21, c.0, d.43

# #Q8. Find the common elements in three arrays.
# #sample i/p=[1,2,3],[2,3,4],[3,4,5] o/p=[3]
# list1=[1,2,3]
# list2=[2,3,4]
# list3=[3,4,5]
# for i in list1:
#     if i in list2 and i in list3:
#         print(i)

# '''Q9. Write a program to calculate and return the sum of distances
# between the adjacent numbers in an array of positive integers
# '''
# mylist = []
# N = int(input("Enter the value of N: "))
# for i in range(N):
#     val = int(input("Enter the value:"))
#     mylist.append(val)
# print(mylist)
# #print(len(mylist))
# sum=0
# for i in range(len(mylist)-1):
#     if i+1 in range(len(mylist)):
#         sum += abs(mylist[i] - mylist[i+1])        
# print(sum)

# #10. Find All Duplicates in a List
# #i/p=[4,3,2,7,8,2,1,5,5], o/p=[2,5]
# nums = [4,3,2,7,8,2,1,5,5]
# duplicates = []
# seen = []
# for i in nums:
#     if i not in seen:
#         seen.append(i)
#     elif i not in duplicates:
#         duplicates.append(i)
# print(duplicates)

# #Remove leading zero from list of integers
# #i/p: [0,0,1,2,0,3,0,0,4]
# str = [0,0,1,2,0,3,0,0,4]
# str1 = []
# i=0
# while i<len(str) and str[i]==0:
#     i+=1
#     str1 = str[i:]
# print(str)
# print(str1)

# #Find the First Missing Positive Integer
# def firstMissingPositive(nums):
#     s = set(nums)
#     i = 1
#     while i in s:
#         i += 1
#     return i
# 
# mylist = [3,4,1,-1]
# print(firstMissingPositive(mylist))

# #Find the Smallest Missing Positive Integer
# nums = [3, 4, -1, 1]
# i = 1
# while True:
#     if i not in nums:
#         print(i)
#         break
#     i += 1

# #Finding Row wise max value in a 2D list
# mylist = [[100, 198, 333, 323], [122, 232, 221, 111], [223, 565, 245, 764]]
# newlist = []
# for i in range(3):
#     j=0
#     max = mylist[i][j]
#     for j in range(4):
#         c_max = mylist[i][j]
#         if max < c_max:
#             max = c_max
#     newlist.append(max)
# 
# print(newlist)