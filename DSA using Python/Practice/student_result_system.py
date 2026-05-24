#WAP to accept three paper marks and 
#calculate total, perentage and check if he/she is passed in all the subject
#so print pass else print fail
#if percentage is greater than 65 and gender=male so he is eligible for placement else not
math = int(input("Enter marks of Maths: "))
phy = int(input("Enter marks of Physics: "))
chem = int(input("Enter marks of Chemistry: "))
if math>=35 and phy>=35 and chem>=35:
    print("Pass")
else:
    print("Fail")
print("total = ",math+phy+chem)
per = (math+phy+chem)/3.0
print("percentage = ",per)

gender = input("Enter your gender as male/female: ")
if per>=65 and gender=="male" or gender=="MALE":
    print("Eligible for Placements")
else:
    print("Not eligible")