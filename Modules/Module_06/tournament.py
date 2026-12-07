from ex3 import CreatureFactory, FlameFactory, TransformCreatureFactory
from ex4 import BattleStrategy, NormalStrategy, AggresiveStrategy


# TODO finish battle:
def battle(entrants: list(tuple[CreatureFactory, BattleStrategy])) -> None: # type: ignore
    entrants[0][0].describe()
    print("vs.")
    entrants[0][1].describe()
    print("\nFight!")
    entrants[0][0].act()
    entrants[0][1].act()

def main() -> None:
    shapeshifters = TransformCreatureFactory()
    shiftling = shapeshifters.create_base()
    flames = FlameFactory()
    flameling = flames.create_base()
    aggresive = AggresiveStrategy()
    normal = NormalStrategy()
    battle([(flameling, normal), (shiftling, aggresive)])