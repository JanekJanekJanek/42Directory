from ex3 import CreatureFactory, FlameFactory, TransformCreatureFactory


def any_factory(factory: CreatureFactory) -> None:
    print("Testing factory:")
    base = factory.create_base()
    evolved = factory.create_evolved()
    print(base.describe())
    print(base.attack())
    print(evolved.describe())
    print(evolved.attack())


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
    any_factory(flames)
    any_factory(shapeshifters)
    in_factory_battle(flames)
    between_factories_battle(flames, shapeshifters)


if __name__ == "__main__":
    main()
