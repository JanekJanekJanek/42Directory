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
        print(f"Flameling attacks normally.")


class Pyrodon(Creature):
    def attack(self) -> None:
        print(f"Flameling attacks normally.")


class TransformCapability(ABC):
    @abstractmethod
    def __init__(self: bool):
        self.is_transformed = False
        self.special_attack = "special attack"

    def attack(self):
        if self.is_transformed:
            print(f"{self.name} uses {self.special_attack}")
        else:
            print(f"{self.name} attacks normally.")

    def transform(self) -> None:
        self.is_transformed = True
        print()

    def revert(self) -> None:
        ...

class Shiftling(Creature, TransformCapability):
    ...

class CreatureFactory(ABC):
    @abstractmethod
    def create_base(self):
        ...

    @abstractmethod
    def create_evolved(self):
        ...

class FlameFactory(CreatureFactory):
    
