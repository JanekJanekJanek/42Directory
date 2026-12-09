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

    for i in range(entrants_num // 2 + 1):
        try:
            print(f"Battle no. {i + 1}:")
            creature_one, strategy_one = entrants[i]
            creature_two, strategy_two = entrants[i + 1]
            creature_one.describe()
            print("vs.")
            creature_two.describe()
            print("    (ง •̀_•́)ง Fight!")
            strategy_one.act(creature_one)
            strategy_two.act(creature_two)
            print()
        except BattleError as e:
            print(f"{e}")
            break


def main() -> None:
    shapeshifters = TransformCreatureFactory()
    shiftling = shapeshifters.create_base()
    flames = FlameFactory()
    flameling = flames.create_base()
    aggresive = AggressiveStrategy()
    normal = NormalStrategy()
    battle([(flameling, normal), (shiftling, aggresive)])


if __name__ == "__main__":
    main()
