from ex0 import CreatureFactory
from .Bloomelle import Bloomelle
from .Sproutling import Sproutling


class HealingCreatureFactory(CreatureFactory):
    
    def create_base(self) -> Sproutling:
        return Sproutling()

    def create_evolved(self) -> Bloomelle:
        return Bloomelle()