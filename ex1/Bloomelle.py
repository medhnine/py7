from ex0.Creature import Creature
from .HealCapability import HealCapability

class Bloomelle(Creature, HealCapability):
    def __init__(self):
        super().__init__("Bloomelle", "Grass/Fairy")

    def attack(self, again=False):
        return f"{self.name} uses Petal Dance!"
    
    def heal(self):
        return f"{self.name} heals itself and others for a large amount"

    