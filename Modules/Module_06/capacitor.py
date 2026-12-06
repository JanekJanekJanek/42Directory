import ex3
from typing import Any


def main() -> None:
    shapeshifters = ex3.factory.TransformCreatureFactory()
    creatures: list[Any] = []
    creatures.append(shapeshifters.create_base())
    creatures.append(shapeshifters.create_evolved())
    for i, creature in enumerate(creatures):
        if i == 0:
            print("Base:")
        else:
            print("Evolved:")
        creature.describe()
        creature.attack()
        creature.transform()
        creature.attack()
        creature.revert()


if __name__ == "__main__":
    main()
