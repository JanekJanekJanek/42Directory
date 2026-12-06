import ex3
from ex3._creatures import Creature, TransformCapability


def main() -> None:
    shapeshifters = ex3.factory.TransformCreatureFactory()
    creatures: list[Creature] = []
    creatures.append(shapeshifters.create_base())
    creatures.append(shapeshifters.create_evolved())
    try:
        for i, creature in enumerate(creatures):
            if i == 0:
                print("Base:")
            else:
                print("Evolved:")
            creature.describe()
            creature.attack()
            if not isinstance(creature, TransformCapability):
                raise TypeError("Non-transforming creature")
            creature.transform()
            creature.attack()
            creature.revert()
    except TypeError as e:
        print(f"{e}")


if __name__ == "__main__":
    main()
