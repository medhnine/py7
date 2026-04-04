from abc import ABC, abstractmethod

class Creature(ABC):
    def __init__(self, name, creature_type):
        self.name = name
        self.type = creature_type

    @abstractmethod
    def attack(self, again=False):
        pass

    def describe(self):
        return f"{self.name} is a {self.type} type Creature"
