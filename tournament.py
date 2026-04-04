from ex0 import AquaFactory, FlameFactory
from ex1 import HealingCreatureFactory, TransformCreatureFactory
from ex2.AggressiveStrategy import AggressiveStrategy
from ex2.DefensiveStrategy import DefensiveStrategy
from ex2.NormalStrategy import NormalStrategy
from ex2.BattleStrategy import BattleStrategy

f1 = AquaFactory()
f2 = FlameFactory()
f3 = HealingCreatureFactory()
f4 = TransformCreatureFactory()


st1 = AggressiveStrategy()
st2 = DefensiveStrategy()
st3 = NormalStrategy()

def battle(opponents: list[tuple]):
    print("*** Tournament ***")
    print(f"{len(opponents)} opponents involved")
    print()
    
    for i in range(len(opponents) - 1):
        for j in range(i + 1, len(opponents)):
            res1 = opponents[i][0].create_base()
            res2 = opponents[j][0].create_base()
            print("* Battle *")
            print(res1.describe())
            print(" vs.")
            print(res2.describe())
            print(" now fight!")
            try:
                print(opponents[i][1].act(res1))
                print(opponents[j][1].act(res2))
            except Exception as e:
                print(f"Battle error, aborting tournament: {e}")
        
            print()
    print()


opponents1 = [(f2, st3), (f3, st2)]
opponents2 = [(f2, st1), (f3, st2)]
opponents3 = [(f1, st3), (f3, st2), (f4, st1)]

print("Tournament 0 (basic)")
print("  [ (Flameling+Normal), (Healing+Defensive) ]")
battle(opponents1)

print("Tournament 1 (error)")
print("  [ (Flameling+Aggressive), (Healing+Defensive) ]")
battle(opponents2)

print("Tournament 2 (multiple)")
print("  [ (Aquabub+Normal), (Healing+Defensive), (Transform+Aggressive) ]")
battle(opponents3)