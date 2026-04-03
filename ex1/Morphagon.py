from ex0.Creature import Creature
from TransformCapability import TransformCapability

class Morphagon(Creature, TransformCapability):
    def __init__(self):
        super().__init__('Morphagon', "Normal")

    def attack(self):
        return f"{self.name} is a {self.type} type Creature"

    def transform(self):
        return f"{self.name} morphs into a dragonic battle form!"
    
    def revert(self):
        return f"{self.name} stabilizes its form."
