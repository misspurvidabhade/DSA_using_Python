'''Substitute n (subn()) function in regular expressions'''
'''it works same like substitute only functin only difference is it also returns the count of number of replacements'''

import re
obj = re.subn('[0-7]','@',"ab3gd6nk.jdiuh5fe")
print(obj)
print("the string is = ", obj[0])
print("the number of replacement is = ", obj[1])