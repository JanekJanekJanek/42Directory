from ex3 import CreatureFactory, FlameFactory, TransformCreatureFactory
from ex4 import BattleStrategy, NormalStrategy, AggressiveStrategy

shapeshifters = TransformCreatureFactory()
shiftling = shapeshifters.create_base()
flames = FlameFactory()
flameling = flames.create_base()

def battle(entrants: tuple[CreatureFactory, BattleStrategy]) -> None:
    ...
