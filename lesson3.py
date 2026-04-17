class Human:
    def __init__(self, name="Human"):
        self.name = name


class car:
    def __init__(self, brand):
        self.brand = brand
        self.passengers = []

    def add_passenger(self, *args):
        for human in args:
            self.passengers.append(human)

    def print_passengers_name(self):
        if not self.passengers:
            print(f"Names of {self.brand} passengers: ")
            for passenger in self.passengers:
                print(passenger.name)
        else:
            print(f"There are no passengers in {self.brand}")



olivia = Human("olivia")
timofej = Human("timofej")
davn = Human("davn")

mercedes = car("Mercedes")

mercedes.add_passenger(olivia, timofej, davn)

mercedes.add_passenger(olivia)
mercedes.add_passenger(timofej)
mercedes.add_passenger(davn)

mercedes.print_passengers_name()



