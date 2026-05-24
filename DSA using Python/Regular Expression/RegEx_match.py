'''Match Function'''

#Match function is used to find a match with beginning

import re
a = input("Enter string to perform match operation:")
mtch = re.match(a, "python is very important language")
print(mtch)
if mtch != None:
    print("match found at beginning level")
    print(mtch.start()," ",mtch.end())
else:
    print("There is no matching at begining level")