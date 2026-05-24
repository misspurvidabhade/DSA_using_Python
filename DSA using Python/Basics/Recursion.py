'''Recursion
1. Factorial Solution
2. capitalizeFirst solution using recursion
3. Calculating power
4. Product of Array using Recursion
5. Reverse a String using Recursion
6. recursiveRange Solution
7. Checking Palindrome using Recursion
8. someRecursive Solution
'''

# #Factorial Solution
# def factorial(num):
#     if num <= 1:
#         return 1
#     return num * factorial(num-1)
#                 #factorial(3)
#                 #factorial(2)
#                 #factorial(1)
#     #4*3*2*1 = 24
# print(factorial(4))

# #capitalizeFirst solution using recursion
# def capitalizeFirst(arr):
#     result = []
#     if len(arr) == 0:
#         return result
# 
#     result.append(arr[0][0].upper() + arr[0][1:]) 
#     return result + capitalizeFirst(arr[1:])
# 
# print(capitalizeFirst(['car','taco','banana']))

# #Calculating power
# def power(base, exponent):
#     if exponent == 0:
#         return 1
#     return base * power(base, exponent-1)
# 
# print(power(2,0))
# print(power(2,2))
# print(power(2,4)) 

# #Product of Array using Recursion
# def productOfArray(arr):
#     if len(arr) == 0:
#         return 1
#     return arr[0] * productOfArray(arr[1:])
# 
# print(productOfArray([1,2,3]))
# print(productOfArray([1,2,3,10]))

# #Reverse a String using Recursion
# def reverse(string):
#     if len(string) <= 1:
#         return string
#     return string[len(string)-1] + reverse(string[0:len(string)-1])
#     # LOGIC: return last_char + reverse(rest_of_string)
#     #WITHOUT LEN(): string[-1] + reverse(string[:-1])
# print(reverse('python'))
# print(reverse('appmillers'))

# #recursiveRange Solution
# def recursiveRange(num):
#     if num <= 0:
#         return 0
#     return num + recursiveRange(num-1)
# 
# print(recursiveRange(6))

# #Checking Palindrome using Recursion
# def isPalindrome(strng):
#     if len(strng) == 0:
#         return True
#     if strng[0] != strng[len(strng)-1]:
#         return False
#     return isPalindrome(strng[1:-1])
# 
# print(isPalindrome('awesome'))
# print(isPalindrome('foobar'))
# print(isPalindrome('tacocat'))
# print(isPalindrome('amanaplanacanalpanama'))
# print(isPalindrome('amanaplanacanalpandemonium'))

# #someRecursive Solution
# def someRecursive(arr,cb):
#     if len(arr) == 0:
#         return False
#     if not(cb(arr[0])):
#         return someRecursive(arr[1:],cb)
#     return True
# 
# def isOdd(num):
#     if num%2 == 0:
#         return False
#     else:
#         return True
#
# print(someRecursive([1,2,3,4], isOdd))
# print(someRecursive([4,6,8,9], isOdd))
# print(someRecursive([4,6,8], isOdd))