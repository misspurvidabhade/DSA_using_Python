'''Search Function in Regular Expressions'''

import re
a = input("Enter string to perform match operation:")
mtch = re.search(a, "python sss dynamic lannn")
print(mtch)
if mtch!=None:
    print((mtch.start()," ",mtch.end()," ",mtch.group()))
else:
    print("There is no matching")