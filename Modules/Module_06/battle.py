from ex3 import CreatureFactory, FlameFactory, TransformCreatureFactory


def flame_factory() -> None:
    print("Testing factory:")
    flames = FlameFactory()
    flameling = flames.create_base()
    pyrodon = flames.create_evolved()
    flameling.describe()
    flameling.attack()
    pyrodon.describe()
    pyrodon.attack()


def transform_factory() -> None:
    print("\nTesting factory:")
    shapeshifters = TransformCreatureFactory()
    shiftling = shapeshifters.create_base()
    morphagon = shapeshifters.create_evolved()
    shiftling.describe()
    shiftling.attack()
    morphagon.describe()
    morphagon.attack()


def in_factory_battle(factory: CreatureFactory) -> None:
    print("\nTesting battle:")
    base = factory.create_base()
    evolved = factory.create_evolved()
    base.describe()
    print("vs.")
    evolved.describe()
    print("\nFight!")
    base.attack()
    evolved.attack()


def between_factories_battle(first: CreatureFactory,
                             second: CreatureFactory) -> None:
    print("\nTesting battle:")
    base_one = first.create_base()
    base_two = second.create_base()
    base_one.describe()
    print("vs.")
    base_two.describe()
    print("\nFight!")
    base_one.attack()
    base_two.attack()


def main() -> None:
    shapeshifters = TransformCreatureFactory()
    flames = FlameFactory()
    flame_factory()
    transform_factory()
    in_factory_battle(flames)
    between_factories_battle(flames, shapeshifters)


if __name__ == "__main__":
    main()
