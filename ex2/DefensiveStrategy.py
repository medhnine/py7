from .BattleStrategy import BattleStrategy
from ex0.Creature import Creature
from ex1.HealCapability import HealCapability

class DefensiveStrategy(BattleStrategy):
    def act(self, creature : Creature):
        return f"{creature.attack()}\n{creature.heal()}"

    def is_valid(self, creature : Creature) -> bool:
        return isinstance(creature, HealCapability)