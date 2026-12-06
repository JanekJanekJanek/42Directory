from ex3 import CreatureFactory, FlameFactory, TransformCreatureFactory
from ex4 import BattleStrategy, NormalStrategy, AggressiveStrategy

shapeshifters = TransformCreatureFactory()
shiftling = shapeshifters.create_base()
flames = FlameFactory()
flameling = flames.create_base()

# TODO finish battle:
def battle(entrants: tuple[CreatureFactory, BattleStrategy]) -> None:
    entrants[0][0].describe()
    print("vs.")
    entrants[0][1].describe()
    print("\nFight!")
    entrants[0][0].attack()
    entrants[0][1].attack()
