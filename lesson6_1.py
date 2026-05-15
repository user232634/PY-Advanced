import random
from xmlrpc.server import CGIXMLRPCRequestHandler

from lesson1 import Student
from lesson4_1 import Parent
from lesson4_3 import child

help(random)

print(__name__)

print(type(5))
print(type(2.34))
print(type("fwa"))
print(type(True))
print(type([1, 2, 3]))
print(type((1, 2, 3)))
print(type({"bob": "+43546334636"}))

class student:
    pass

nick = Student()
print(type(nick))

class Human:
    def __init__(self, name):
        self.name = name

    def eat(self):
        print("eating...")

daun = Human("Daun")
print(dir(daun))

print(dir())

print(hasattr(student, "Daun"))
print(hasattr(daun, "Age"))

print(getattr(daun, "Name", "Unknown"))
print(getattr(student, "Age", "Unknown"))

def hello():
    print("hello")

x = 10

print(callable(x))
print(callable(x))

class parent:
    pass

class Child(parent):
    pass

print(issubclass(Child, parent))
print(issubclass(parent, Child))

makarius = Parent()
print(isinstance(makarius, Parent))
print(isinstance(makarius, Child))

makarius = child()
print(isinstance(makarius, Child))
print(isinstance(makarius, Parent))