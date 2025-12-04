## Animal is-a object
class Animal(object):
    def __init__(self, name):
        self.name = name

    def speak(self):
        return f"{self.name} makes an indistinct animal sound."

    def move(self):
        return f"{self.name} moves around."

## Dog is-a Animal
class Dog(Animal):

    def speak(self):
        return f"{self.name} barks!"

    def fetch(self):
        return f"{self.name} fetches a ball."

## Cat is-a Animal
class Cat(Animal):

    def speak(self):
        return f"{self.name} meows."

    def scratch(self):
        return f"{self.name} scratches the couch!"

## Person is-a object
class Person(object):

    def __init__(self, name):
        self.name = name 
        self.pet = None

    def speak(self):
        return f"{self.name} says hello."

    def adopt(self, pet):
        self.pet = pet
        return f"{self.name} adopts {pet.name}."

## Employee is-a Person
class Employee(Person):

    def __init__(self, name, salary):
        super(Employee, self).__init__(name)
        self.salary = salary

    def speak(self):
        return f"{self.name} says: 'I need a raise.'"

    def work(self):
        return f"{self.name} works hard for ${self.salary} a year."

## Fish is-a object
class Fish(object):

    def swim(self):
        return "The fish swims around."

## Salmon is-a Fish
class Salmon(Fish):

    def swim(self):
        return "The salmon swims upstream."

## Halibut is-a Fish
class Halibut(Fish):

    def swim(self):
        return "The halibut glides along the ocean floor."


## Instances
rover = Dog("Rover")
satan = Cat("Satan")
mary = Person("Mary")
mary.pet = satan
frank = Employee("Frank", 120000)
frank.pet = rover
flipper = Fish()
crouse = Salmon()
herry = Halibut()

## Demo of behavior differences
print(rover.speak())
print(rover.fetch())
print(satan.scratch())
print(mary.speak())
print(frank.speak())
print(frank.work())
print(crouse.swim())
print(herry.swim())