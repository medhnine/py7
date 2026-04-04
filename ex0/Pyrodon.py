from ex0.Creature import Creature

class Pyrodon(Creature):
    def __init__(self):
        super().__init__("Pyrodon", "Fire/Flying")

    def attack(self, again=False):
        return f"{self.name} uses Flamethrower"