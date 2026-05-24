'''Content
1. Demonstrating Called and Calling Function
2. Positional Argument (positions are fixed)
3. keyword argument
4. default argument
5. variable length argument/ variable number of argument
'''

# def hello(): #called function
#     print("Hello World!")
# 
# hello() #calling function
# hello()

# #Positional Argument (positions are fixed)
# def arithmetic(a,b):
#     sum = a+b
#     sub = a-b
#     mul = a*b
#     div = a/b
#     return sum,sub,mul,div #will return values in tuple
#
# result = arithmetic(6,5)
# print("Arithmetic = ",result)

# #keyword argument
# def credential(username, password):
#     if username == password:
#         print("login successfully")
#     else:
#         print("invalid credentials")
#
# credential(username = "admin", password = "admin")

# #default argument
# def cityName(city = "Pune"):
#     print(city)
#
# cityName("Nagpur")
# cityName("Mumbai")
# cityName()

# #variable length argument/ variable number of argument
# def cityName(*name):
#     print(name)
#
# cityName("Nagpur", "Delhi", "Mumbai", "Pune")
