'''Contents
1. Write a program to remove duplicate characters
2. Write a program to reverse a string
3. Write a program to check palindrome string
4. Write a program to check anagram string
5. WAP to see number of consonants and vowels in a string
6. WAP to count words in a string
7. WAP to remove special characters and blank spaces from string
8. Title case a sentence
9. Program for counting letters in string including spaces
10. Count substrings in a String
11. Removing spaces from the string using: strip(), lstrip(), rstrip()
12. Reversse Each Word in a String
13. Write a program to acess each character of string in
    forward and backward direction by using while loop
14. Finding vowels from given word
15. Move special characters in front
16. character frequency counting in string
    output compression-like format
'''

# #Q1. Write a program to remove duplicate characters
# #i/p=prashant o/p=prashnt
# name = 'prashant'
# name1=''
# #print(type(name1)) #prints variable type
# for i in name:
#     if i not in name1:
#         name1 += i
# print(name1)

# #Q2. Write a program to reverse a string
# #i/p=prashant o/p=tnahsarp
# name = 'prashant'
# name1=''
# N = len(name)
# for i in range(N-1,-1,-1):
#     name1+=name[i]
# print(name1)

# #Q3. Write a program to check palindrome string
# name = 'prashant'
# name1=''
# N = len(name)
# for i in range(N-1,-1,-1):
#     name1+=name[i]
# if name1==name:
#     print("Palindrome")
# else:
#     print("Not palindrome")
# #==========OR==================
# name = 'racecar'
# print(name)
# print(name[::-1])
# if name == name[::-1]:
#     print("palindrome")
# else:
#     print("not palindrome")

# #Q4. Write a program to check anagram string
# name = 'listen'
# name1='silent'
# N = len(name)
# N1 = len(name1)
# if N1!=N:
#     print("Not anagram")
# else:
#     for i in name:
#         if i not in name1:
#             print("not anagram")
#             break
#     else:
#         print("anagram")

# #Q5. WAP to see number of consonants and vowels in a string
# vowels = ['a','e','i','o','u']
# name = "hello"
# cons = 0
# vow = 0
# for i in name:
#     if i in vowels:
#         vow+=1
#     else:
#         cons+=1
# print("cons = ",cons)
# print("vowels = ",vow)

# #Q6. WAP to count words in a string
# s = input("Enter a string: ")
# count = 1
# for i in s:
#     if i == " ":
#         count += 1
# print("Number of words:", count)

# #Q7. WAP to remove special characters and blank spaces from string
# var = 'gasgg54@#vscsd!s*'
# count = 0
# z=ord(i)
# print(z)
# if z>=97 and z<=122:
#     continue
# elif z>48 and z<=57:

# #Q8. Title case a sentence
# #i/p=this is a test o/p=This Is A Test
# s = 'this is a test'
# print(s.title())

# #Q9. Program for counting letters in string including spaces
# str = 'This is a sentence'
# blank=0
# for i in str:
#     if i is chr:
#         continue
#     else:
#         blank+=1
# print("No. of letters = ",blank)

# #Q10. Count substrings in a String
# #i/p = abababab and ab, o/p = 4
# str = "abababab"
# count = 0
# for i in range(len(str)-1):
#     if str[i:i+2] == "ab":
#         count += 1
# print(count)

# #Example
# #Removing spaces from the string
# #1. rstrip() ===> To remove spaces at right hand side
# #2. lstrip() ===> To remove spaces at left hand side
# #3. strip() ====> To remove spaces from both sides
# 
# city = input("Enter your city Name:")
# scity = city.strip()
# if scity == 'Hyderabad':
#     print("Hello Hyderbadi.. Adab")
# elif scity == 'Chennai':
#     print("Hello Madrasi.. Vanakkam")
# elif scity == 'Bangalore':
#     print("Hello Kanndiga.. Shubhodaya")
# else:
#     print("Your entered city is invalid")

# #Reversse Each Word in a String
# #i/p = Hello world, o/p = olleH dlrow
# s = "Hello world"
# words = s.split()
# result = []
# for word in words:
#     result.append(word[::-1])
# print(" ".join(result))

# #Write a program to acess each character of string in
# #forward and backward direction by using while loop
# #i/p = 'Learning Python is very easy
# 
# str = "Learning Python is very easy"
# i = 0
# while i < (len(str)): 
#     print(str[i])
#     i += 1
# i = len(str)-1
# while i >= 0:
#     print(str[i])
#     i -= 1
# 
# #================= OR ==============
# 
# s = "Learning Python is very easy!"
# n = len(s)
# i = 0
# print("Forward Direction")
# while i<n:
#     print(s[i], end='')
#     i += 1
# print()
# print("Backward direction")
# i = -1
# while i>= -n:
#     print(s[i], end='')
#     i = i-1

# #Finding vowels from given word
# v = ['a','e','i','o','u']
# w = input("Enter the word where we will search the vowels: ")
# found = []
# for i in w:
#     if i in v:
#         if i not in found:
#             found.append(i)
# print('Found vowels = ',found)
# print(len(found)' Unique vowels are found from the give word ',w)

#Move special characters in front
# #i/p - prashant*is*a*good*programmer
# #o/p - ****prashantisagoodprogrammer
# name = 'prashant*is*a*good*programmer'
# newname = ''
# val = '' 
# for i in name:
#     if i !='*':
#         newname += i
#     else:
#         val += i
# 
# print(newname)
# print(str(val + newname))

#Character Frequency
#i/p - aaabbbccceeeeffggg
#o/p - a3b4c3e4f2g3
# name = 'aaabbbccceeeeffggg'
# newname = {}
# for i in range(len(name)):
#     key = name[i]
#     count = 0
#     for j in range(len(name)):
#         if key == name[j]:
#             count += 1
#     newname[key] = count
# #print(newname)
# for i,j in newname.items():
#     print(i,j,sep = "", end = '')