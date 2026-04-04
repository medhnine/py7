from ex0.Creature import Creature
from .HealCapability import HealCapability

class Sproutling(Creature, HealCapability):
    def __init__(self):
        super().__init__("Sproutling", "Grass")

    def attack(self, again=False):
        return f"{self.name} uses  Vine Whip!"
    
    def heal(self):
        return f"{self.name} heals itself for a small amount"