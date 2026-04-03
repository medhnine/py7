from ex0.Creature import Creature

class Torragon(Creature):
    def __init__(self):
        super().__init__("Torragon", "Water/Dragon")

    def attack(self):
        return f"{self.name} uses Hydro Pump!"