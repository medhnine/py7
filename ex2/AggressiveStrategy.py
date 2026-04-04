from .BattleStrategy import BattleStrategy
from ex0.Creature import Creature
from ex1.TransformCapability import TransformCapability

class AggressiveStrategy(BattleStrategy):
    def act(self, creature : Creature):
         if not self.is_valid(creature):
             raise Exception(f"Invalid Creature '{creature.name}' for this aggressive strategy")
         return f"{creature.transform()}\n{creature.attack(True)}\n{creature.revert()}"

    def is_valid(self, creature : Creature) -> bool:
        return isinstance(creature, TransformCapability)

    