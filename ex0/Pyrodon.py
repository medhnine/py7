from ex0.Creature import Creature

class Pyrodon(Creature):
    def __init__(self):
        super().__init__("Pyrodon", "Fire/Flying")

    def attack(self):
        return f"{self.name} uses Flame Burst!"