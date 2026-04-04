from ex0 import CreatureFactory
from .Shiftling import Shiftling
from .Morphagon import Morphagon

class TransformCreatureFactory(CreatureFactory):
    
    def create_base(self) -> Shiftling:
        return Shiftling()

    def create_evolved(self) -> Morphagon:
        return Morphagon()