import random

class Student:
    def __init__(self, name):
        self.name = name
        self.gladness = 50
        self.progress = 0
        self.alive = True

    def to_study(self):
        print("time to study")
        self.progress += 0.12
        self.gladness -= 5

    def to_sleep(self):
        print("time to sleep")
        self.gladness += 3

    def to_chill(self):
        print("time to chill")
        self.gladness += 5
        self.progress -= 0.1

    def is_alive(self):
        if self.progress < -0.5:
            print("executed")
        elif self.gladness <= 0:
            print("Depression!")
            self.alive = False
        elif self.progress > 5:
            print("GZ - passed")
            self.alive = False

    def end_of_day(self):
        print(f"Gladness is = {self.gladness}")
        print(f"Progress is = {round(self.progress, 2)}")

    def live(self, day):
        day = "Day " + str(day) + " of " + self.name + " life!"
        print(f"{day:=^50}")

        live_cube = random.randint(1, 10)

        if live_cube == 1:
            self.to_study()
        elif live_cube == 2:
            self.to_sleep()
        else:
            self.to_chill()

        self.end_of_day()
        self.is_alive()

timofej = Student("timofej")

for day in range(1, 366):
    if not timofej.alive:
        break
    timofej.live(day)

