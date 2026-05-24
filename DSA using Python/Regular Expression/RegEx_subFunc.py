'''Substitute (sub()) function in regular expressions'''

import re
obj = re.sub('[a-z0-9s]','*','2345 ABCD habc deff')
print(obj)