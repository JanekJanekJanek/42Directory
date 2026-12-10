from ex3 import CreatureFactory, FlameFactory, TransformCreatureFactory


def flame_factory() -> None:
    print("Testing factory:")
    flames = FlameFactory()
    flameling = flames.create_base()
    pyrodon = flames.create_evolved()
    print(flameling.describe())
    print(flameling.attack())
    print(pyrodon.describe())
    print(pyrodon.attack())


def transform_factory() -> None:
    print("\nTesting factory:")
    shapeshifters = TransformCreatureFactory()
    shiftling = shapeshifters.create_base()
    morphagon = shapeshifters.create_evolved()
    print(shiftling.describe())
    print(shiftling.attack())
    print(morphagon.describe())
    print(morphagon.attack())


def in_factory_battle(factory: CreatureFactory) -> None:
    print("\nTesting battle:")
    base = factory.create_base()
    evolved = factory.create_evolved()
    print(base.describe())
    print("vs.")
    print(evolved.describe())
    print("\nFight!")
    print(base.attack())
    print(evolved.attack())


def between_factories_battle(first: CreatureFactory,
                             second: CreatureFactory) -> None:
    print("\nTesting battle:")
    base_one = first.create_base()
    base_two = second.create_base()
    print(base_one.describe())
    print("vs.")
    print(base_two.describe())
    print("\nFight!")
    print(base_one.attack())
    print(base_two.attack())


def main() -> None:
    shapeshifters = TransformCreatureFactory()
    flames = FlameFactory()
    flame_factory()
    transform_factory()
    in_factory_battle(flames)
    between_factories_battle(flames, shapeshifters)


if __name__ == "__main__":
    main()
