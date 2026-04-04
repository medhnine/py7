from ex0.Creature import Creature

class Flameling(Creature):
    def __init__(self):
        super().__init__("Flameling", "Fire")

    def attack(self, again=False):
        return f"{self.name} uses Ember!"