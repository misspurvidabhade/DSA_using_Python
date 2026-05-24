class RBI: #parent class
    def home_load(self):
        print("Home Loan ROI = 8%")

    def education_loan(self):
        print("RBI Education loan ROI = 9%")

class SBI(RBI): #child class
    def education_loan(self):
        print("SBI Education loan ROI = 10%")
        super().education_loan() #super() to call parent class method

obj = SBI()
obj.education_loan() #this will call child class method
