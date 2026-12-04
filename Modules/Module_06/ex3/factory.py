from . import _creatures  # noqa: I001 (ruff ignore line)
from abc import ABC, abstractmethod


class CreatureFactory(ABC):
    @abstractmethod
    def create_base(self) -> None:
        ...

    @abstractmethod
    def create_evolved(self) -> None:
        ...


class FlameFactory(CreatureFactory):
    def create_base(self) -> _creatures.Creature:
        return _creatures.Flameling()

    def create_evolved(self) -> _creatures.Creature:
        return _creatures.Pyrodon()


class TransformCreatureFactory(CreatureFactory):
    def create_base(self) -> _creatures.Creature:
        return _creatures.Shiftling()

    def create_evolved(self) -> _creatures.Creature:
        return _creatures.Morphagon()
