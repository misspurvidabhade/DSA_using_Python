'''Logging'''

import logging
logging.basicConfig(filename="errormsgs.txt", level=logging.DEBUG)
try:
    a=int(input("Enter first integer:"))
    b=int(input("Enter first integer:"))
    print(a/b)
except (ZeroDivisionError, ValueError) as message:
    print(message)
    logging.exception(message)
print("Logging Level is set up. Check 'errormsgs.txt' for log details.")