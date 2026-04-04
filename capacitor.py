# import os
# import sys

# sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from ex1 import HealingCreatureFactory
from ex1 import TransformCreatureFactory

if __name__=="__main__":
    healing = HealingCreatureFactory()
    f1 = healing.create_base()
    f2 = healing.create_evolved()

    print("Testing Creature with healing capability\n base:")
    print(f1.describe())
    print(f1.attack())
    print(f1.heal())

    print(" evolved:")

    print(f2.describe())
    print(f2.attack())
    print(f2.heal())
    print()
    print("Testing Creature with transform capability\n base:")
    f3 = TransformCreatureFactory()
    f1 = f3.create_base()
    f2 = f3.create_evolved()
    print(f"{f1.describe()}")
    print(f"{f1.attack()}")
    print(f"{f1.transform()}")
    print(f"{f1.attack(True)}")
    print(f"{f1.revert()}")

    print(" evolved:")

    print(f"{f2.describe()}")
    print(f"{f2.attack()}")
    print(f"{f2.transform()}")
    print(f"{f2.attack(True)}")
    print(f"{f2.revert()}")

