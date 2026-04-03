from ex0.Creature import Creature
from TransformCapability import TransformCapability

class Shiftling(Creature, TransformCapability):
    def __init__(self):
        super().__init__("Shiftling", "Normal")

    def attack(self):
        return f"{self.name} is a {self.type} type Creature"

    def transform(self):
        return f"{self.name} shifts into a sharper form!"
    
    def revert(self):
        return f"{self.name} returns to normal."