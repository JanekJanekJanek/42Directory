from ex3 import CreatureFactory, FlameFactory, TransformCreatureFactory
from ex4 import BattleStrategy, NormalStrategy, AggressiveStrategy, BattleError


# TODO finish battle:
def battle(entrants: list[tuple[CreatureFactory, BattleStrategy]]) -> None:
    entrants_num = len(entrants)
    print(f"⚔️ Torunament ⚔️\n{entrants_num} opponents involved\n")

    if entrants_num <= 1:
        return print("Not enough creatures for tournament :(")
    if entrants_num % 2 == 0:
        entrants_num -= 1

    i = 0
    for count, first in enumerate(entrants):
        for second in entrants[count + 1:]:
            if count < entrants_num:
                try:
                    print(f"Battle no. {i + 1}:")
                    factory_one, strategy_one = first
                    factory_two, strategy_two = second
                    creature_one = factory_one.create_base()
                    creature_two = factory_two.create_base()
                    creature_one.describe()
                    print("vs.")
                    creature_two.describe()
                    print("    (ง •̀_•́)ง Fight!")
                    strategy_one.act(creature_one)
                    strategy_two.act(creature_two)
                    print()
                except BattleError as e:
                    print(f"{e}")
                    return
                i += 1


def main() -> None:
    shapeshifters = TransformCreatureFactory()
    flames = FlameFactory()
    aggresive = AggressiveStrategy()
    normal = NormalStrategy()
    print("Tournament 0 (basic)")
    battle([(flames, normal), (shapeshifters, aggresive)])
    print("Tournament 1 (error)")
    battle([(shapeshifters, aggresive), (flames, aggresive)])


if __name__ == "__main__":
    main()
