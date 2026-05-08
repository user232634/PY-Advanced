class Grandparents:
    height = 150
    statiety = 100
    age = 60

class Parent(Grandparents):
    age = 40

class Child(Parent):
    height = 50

    def __init__(self):
        print(self.height)
        print(self.statiety)
        print(self.age)

daun = Child()