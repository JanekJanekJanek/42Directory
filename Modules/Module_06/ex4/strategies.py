from abc import ABC, abstractmethod
from ex3 import Creature, TransformCapability


class BattleError(Exception):
    def __init__(self, message: str = "Unknown battle error") -> None:
        self._message = message
        super().__init__(self._message)

    def __str__(self) -> str:
        return f"{self.__class__.__name__}: "\
               f"Invalid '{self._message}' for this aggresive strategy"


class BattleStrategy(ABC):
    @abstractmethod
    def act() -> None:
        ...

    @abstractmethod
    def is_valid() -> bool:
        ...

class NormalStrategy(BattleStrategy):
    def act(self, entrant: Creature) -> None:
        if self.is_valid(entrant):
            entrant.attack()
        else:
            raise BattleError(entrant.name)

    def is_valid(entrant: Creature) -> bool:
        if isinstance(entrant, Creature):
            return True
        return False


class AggressiveStrategy(BattleStrategy):
    def act(self, entrant: Creature) -> None:
        if self.is_valid(entrant):
            entrant.transform()
            entrant.attack()
            entrant.revert()
        else:
            raise BattleError(entrant.name)

    def is_valid(entrant: Creature) -> bool:
        if isinstance(entrant, TransformCapability):
            return True
        return False
