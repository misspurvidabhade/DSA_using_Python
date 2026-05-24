'''Contents - Printing different differnt patterns
1. prints matrix like [[1,1,1],[2,2,2],[3,3,3]] 
2. prints matrix like [[A,A,A],[B,B,B],[C,C,C]] according to no. of rows given
3. Prints triangle of stars
4. Prints inverted triagle of alphabets
5. Prints triangle of stars with sleep timer
'''

# #Pattern (prints matrix of [[1,1,1],[2,2,2],[3,3,3]])
# for i in range(1,4):
#     for j in range(1,4):
#         print(i,end=" ")
#     print()

# #Pattern example (prints matrix of [[A,A,A],[B,B,B],[C,C,C]])
# n = int(input("Enter the number of rows:"))
# for i in range(1,n+1): #Usually it works as n-1, so when n+1-1=n takes correct no of lines.
#     for j in range(1,n+1):
#         print(chr(64+i),end=" ") #converts no. into ascii code and prints that much line
#     print()

# #Pattern example (Prints triangle of stars)
# n = int(input("Enter the number of rows:"))
# for i in range(1,n+1): #Usually it works as n-1, so when n+1-1=n takes correct no of lines.
#     for j in range(1,1+i):
#         print("*",end=" ")
#     print()

# #Pattern example (Prints inverted triagle of alphabets)
# n = int(input("Enter the number of rows:"))
# for i in range(1,n+1):
#     for j in range(1,n+2-i):
#         print(chr(64+j),end=" ")
#     print()

# #Pattern example (Pritns triangle of stars)
# import time
# n = int(input("Enter the number of rows:"))
# for i in range(1,n+1): 
#     print(" "*(n-1),end=" ")
#     for j in range(1,i+1):
#         time.sleep(3)
#         print("*",end=" ")
#     print()