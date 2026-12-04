from abc import ABC, abstractmethod


class Creature(ABC):
    def __init__(self, name: str, type: str) -> None:
        self.name = name
        self.type = type

    @abstractmethod
    def attack(self) -> None:
        ...

    def describe(self) -> None:
        print(f"{self.name},{self.type}")


class Flameling(Creature):
    def attack(self) -> None:
        print("Flameling attacks normally.")


class Pyrodon(Creature):
    def attack(self) -> None:
        if hasattr(self, "is_transformed") and self.is_transformed:
            print("Flameling attacks specially.")
        else:
            print("Flameling attacks normally.")


class TransformCapability(ABC):
    @abstractmethod
    def __init__(self) -> None:
        self.is_transformed = False
        self.special_attack = "special attack"

    def transform(self) -> None:
        self.is_transformed = True
        print()

    def revert(self) -> None:
        self.is_transformed = True
        print()


class Shiftling(Creature, TransformCapability):
    ...


class Morphagon(Creature, TransformCapability):
    ...
