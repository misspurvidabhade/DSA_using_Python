class RBI: #parent class
    def __intit__(self):
        print("Parent class constructor")


class SBI(RBI): #child class
    def __init__(self):
        print("Child class constructor")
        super().__init__()

obj = SBI()
