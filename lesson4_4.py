class computer:
    def __innit__(self):
        super().__init__()
        self.memory = 128

    def calculate(self):
        print("calculating...")

class display:
    def __innit__(self):
        super().__init__()
        self.resoloution = "4k"

    def display(self):
        print("displaying...")

class smartphone(computer, display):
    def print_info(self):
        print(self.memory)
        print(self.resoloution)

iphone = smartphone()
iphone.display()
iphone.calculate()
iphone.print_info()