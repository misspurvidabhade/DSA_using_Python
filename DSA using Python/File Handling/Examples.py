'''Example of File Handling
demonstrating :- Creation of student.csv file and adding student's data to it'''

#columns: stuId,studName,phy,chem,math,total,percentage,result
#input: stuId, stuName, phy, chem, math
#calculate: total, percentage
#check condition all paper marks >= 40 pass else fail
import csv
f = open("student.csv", 'a',newline="")
a = csv.writer(f)
a.writerow(["stuId","stuName","phy","chem","math","total","percentage","result"])

stuId = int(input("Enter Student Id:"))
stuName = input("Enter Student Name:")
phy = int(input("Enter Physics Marks:"))
chem = int(input("Enter Chemistry Marks:"))
math = int(input("Enter Maths Marks:"))
total = phy+chem+math
percentage = total/3
if phy>=40 and chem>=40 and math>=40:
    result = "pass"
else:
    result = "fail"


a.writerow([stuId,stuName,phy,chem,math,total,percentage,result])
print("Student data inserted successfully.")