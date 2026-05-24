'''File Handling Implementation'''

import csv
f = open("employee.csv", 'a')
#In csv to write and read you need to create an object
a = csv.writer(f)
#a.writerow(["EmpID","Emp Name","Emp Age"]) #commented because we have already created file with columns and 
                                            #it should not happen again

empid = int(input("Enter Employee Id:"))
empname = input("Enter Employee Name:")
age = int(input("Enter Employee Age:"))
a.writerow([empid,empname,age])
print("File has created")