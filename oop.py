# # Задание № 1--------------------------------------------------------------------------------------------------
# это задание было самым сложным для меня. Я пользовалась и конспектами, которые не помогли, и чатом GPT.
#
# class Person:
#     def __init__(self, name):
#         self.name = name
#         self.__age = 18
#
#     def set_age(self, age):
#         # setter
#         if age > 0:
#             self.__age = age
#         else:
#             print("возраст неправильно веден.")
#
#     def get_age(self):
#         return self.__age
#
# p = Person("Zhyldyz")
# p.set_age(25)
# print(p.get_age())
# p.set_age(-5)


# Задание # 2----------------------------------------------------------------------------------------------------
# Эта задание самое легкое из всех. Но все равно посмотрела конспект. Чатом GPT не пользовалась.

# class Animal:
#     def __init__(self, name):
#         self.name = name
#
#     def speak(self):
#         return f"I am an animal"
#
# class Dog(Animal):
#     def speak(self):
#         return f"Woof"
#
# class Cat(Animal):
#     def speak(self):
#         return f"Meow"
#
# dog = Dog("Buddy")
# cat = Cat("Kitty")
# print(dog.name, dog.speak())
# print(cat.name, cat.speak())


# Задание # 3-----------------------------------------------------------------------------------------------------
#Пользовалась конспектами и вообще у Pycharm сильная подсказка, почти за меня написал. Чатом GPT просто
# проверила, из-за вызова в условии.

# class Vehiclе:
#     def move(self):
#         return f"Vehicle is moving"
#
# class Car(Vehiclе):
#     def move(self):
#         return f"Car is driving"
#
# class Bicyclе(Vehiclе):
#     def move(self):
#         return f"Bicycle is pedaling"
#
# car = Car()
# bike = Bicyclе()
# # print(move(car))    чета я не поняла. В условии вызывается как отдельная функция,
# # print(move(bike))    а "move" у меня метод внутри класса.
#
# print(car.move())  # здесь вызвала как медот.
# print(bike.move())

# Задание # 4 ----------------------------------------------------------------------------------------------------
# Задание было средним по сложности. Чатом GPT я не пользовалась. Пользовалась констпектом.

from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

class Rectаngle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return self.radius **2    # как я поняла нужно площадь круга найти. формулу я не помню.


rect = Rectаngle(10,5)
circle = Circle(7)
print(rect.area())
print(circle.area())




