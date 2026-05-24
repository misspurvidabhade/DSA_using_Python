'''FullMatch() Function

1. Example of FullMatch
2. Write a python program to check whether the given mail is valid or not?
'''

# #1. Example of FullMatch
# import re
# a = input("Enter string to perform match operation: ")
# mtch = re.fullmatch(a, "pythonisvery")
# print(mtch)
# if mtch!=None:
#     print("match found")
#     print(mtch.start()," ",mtch.end())
# else:
#     print("Full match not found")

# #2. Write a python program to check whether the given mail is valid or not?
# import re
# s = input("Enter mail id:")
# m = re.fullmatch("\w[a-zA-Z0-9_.]*@gmail.com",s)
# if m!=None:
#     print("Valid")
# else:
#     print("Invalid")
# #================== OR ==========================
# import re
# s = input("Enter mail id:")
# m = re.fullmatch("\w[a-zA-Z0-9_.]*@rbunagpur.in",s)
# if m!=None:
#     print("Valid")
# else:
#     print("Invalid")

#3. Write a program to check the valid mobile number
import re
mo = input("Enter mobile number: ")
obj = re.fullmatch("[0-9.+]\d{9}",mo)
if obj!=None:
    print("Valid")
else:
    print("Invalid")