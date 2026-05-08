class helloworld:
    name = "hello"
    _name = "_hello"
    __name = "__hello"

    def __init__(self):
        self.world = "world"
        self._world = "_world"
        self.__world = "__world"

    def printer(self):
        print(self.world)
        print(self.name)
        print(self._name)
        print(self.__name)
        print(self._world)
        print(self.__world)

hey = helloworld()
hey.printer()

class hello(helloworld):
    def __init__(self):
        print(self.__hello)

hi = hello()    