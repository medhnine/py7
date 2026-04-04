from ex0.Creature import Creature

class Aquabub(Creature):
    def __init__(self):
        super().__init__("Aquabub", "Water")

    def attack(self, again=False):
        return f"{self.name} uses Water Gun!"