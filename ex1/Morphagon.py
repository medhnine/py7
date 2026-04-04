from ex0.Creature import Creature
from .TransformCapability import TransformCapability

class Morphagon(Creature, TransformCapability):
    def __init__(self):
        super().__init__('Morphagon', "Normal")

    def attack(self, again=False):
        if again:
            return f"{self.name} unleashes a devastating morph strike!"
        return f"{self.name} attacks normally."

    def transform(self):
        return f"{self.name} morphs into a dragonic battle form!"
    
    def revert(self):
        return f"{self.name} stabilizes its form."
