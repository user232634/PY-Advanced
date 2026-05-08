class hello():
    def __init__(self):
        print("hello")

class helloworld(hello):
    def __init__(self):
        super().__init__()
        print("World")

hello_world = helloworld()

class class1:
    var = 20

    def __init__(self):
        self.var = 10

class class2(class1):
    def __init__(self):
        print(self.var)
        super().__init__()
        print(self.var)
        print(super().var)


class2 = class2()

class grandparents:
    def about(self):
        print("grandparents")

    def about_myself(self):
        print("i like to smoke")

class parent(grandparents):
    def about_myself(self):
        print("i am boring")

class child(parent):
    def __init__(self):
        super().about()
        super().about_myself()

timofej = child()
