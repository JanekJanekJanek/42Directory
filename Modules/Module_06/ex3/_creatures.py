from abc import ABC, abstractmethod


class Creature(ABC):
    def __init__(self) -> None:
        self.name = ""
        self.type = ""

    @abstractmethod
    def attack(self) -> None:
        ...

    def describe(self) -> None:
        print(f"{self.name} is a {self.type} type creature.")


class Flameling(Creature):
    def __init__(self) -> None:
        self.name = "🔥 Flameling"
        self.type = "Fire"

    def attack(self) -> None:
        print(f"{self.name} uses Ember!")


class Pyrodon(Creature):
    def __init__(self) -> None:
        self.name = "🌋 Pyrodon"
        self.type = "Fire/Flying"

    def attack(self) -> None:
        print(f"{self.name} uses Flamethrower!")


class TransformCapability(ABC):
    @abstractmethod
    def transform(self) -> None:
        ...

    @abstractmethod
    def revert(self) -> None:
        ...


class Shiftling(Creature, TransformCapability):
    def __init__(self) -> None:
        self.name = "🦎 Shiftling"
        self.type = "Normal"
        self.attack_message = f"{self.name} attacks normally."

    def attack(self) -> None:
        print(self.attack_message)

    def transform(self) -> None:
        print(f"{self.name} shifts into a sharper form")
        self.attack_message = f"{self.name} performs a boosted strike!"

    def revert(self) -> None:
        print(f"{self.name} returns to normal")
        self.attack_message = f"{self.name} attacks normally."


class Morphagon(Creature, TransformCapability):
    def __init__(self) -> None:
        self.name = "🦖 Morphagon"
        self.type = "Normal/Dragon"
        self.attack_message = f"{self.name} attacks normally."

    def attack(self) -> None:
        print(self.attack_message)

    def transform(self) -> None:
        print(f"{self.name} morphs into a dragonic battle form!")
        self.attack_message = f"{self.name} unleashes" +\
                              "a devastating morph strike!"

    def revert(self) -> None:
        print(f"{self.name} stabilizes its form.")
        self.attack_message = f"{self.name} attacks normally."
