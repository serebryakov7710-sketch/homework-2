# публичный доступ
class Car:
    def __init__(self, marka, color):
        self.marka = marka
        self.color = color

car1 = Car("Toyota", "Белый")
print(car1.marka, car1.color)

print()

# защищенный доступ
class Phone:
    def __init__(self, model, zaryad):
        self.model = model
        self._zaryad = zaryad

phone1 = Phone("Redmi Note 13", 85)
print(phone1.model, phone1._zaryad)

print()

# приватный доступ
class Card:
    def __init__(self, vladelec, pin):
        self.vladelec = vladelec
        self.__pin = pin

    def show_pin(self):
        print(self.__pin)

card1 = Card("Максим", 4590)
print(card1.vladelec)
card1.show_pin()
