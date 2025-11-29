from abc import ABC, abstractmethod
class Animal(ABC):
    @abstractmethod
    def move(self):
        pass
class Human(Animal):
    def move(self):
        print("I can walk and I can run")
class snake(Animal):
    def move(self):
        print("I can crawl")
class dog(Animal):
    def move(self):
        print("I can bark")
class bird(Animal):
    def move(self):
        print("I can fly")
class lion(Animal):
    def move(self):
        print("I can roar")
h=Human()
s=snake()
d=dog()
b=bird()
l=lion()

h.move()
s.move()
d.move()
b.move()
l.move()