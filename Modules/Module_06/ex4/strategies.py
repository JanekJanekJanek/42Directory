from abc import ABC, abstractmethod

from ex3._creatures import Creature, TransformCapability


class BattleError(Exception):
    def __init__(self, message: str = "entity") -> None:
        self._message = message
        super().__init__(self._message)

    def __str__(self) -> str:
        return f"⚠️  {self.__class__.__name__}: aborting torunament: " +\
               f"Invalid entity '{self._message}' for this aggresive strategy"


class BattleStrategy(ABC):
    @abstractmethod
    def act(self, entrant: Creature) -> None:
        ...

    @abstractmethod
    def is_valid(self, entrant: Creature) -> bool:
        ...


class NormalStrategy(BattleStrategy):
    def act(self, entrant: Creature) -> None:
        if self.is_valid(entrant):
            print(entrant.attack())
        else:
            raise BattleError(entrant.name)

    def is_valid(self, entrant: Creature) -> bool:
        return isinstance(entrant, Creature)


class AggressiveStrategy(BattleStrategy):
    def act(self, entrant: Creature) -> None:
        if not self.is_valid(entrant):
            raise BattleError(entrant.name)
        if not isinstance(entrant, TransformCapability):
            raise BattleError(entrant.name)
        entrant.transform()
        print(entrant.attack())
        entrant.revert()

    def is_valid(self, entrant: Creature) -> bool:
        return isinstance(entrant, TransformCapability)
