import typing
from abc import ABC, abstractmethod


class DataProcessor(ABC):
    @abstractmethod
    def validate(self, data: typing.Any) -> bool:
        ...

    @abstractmethod
    def ingest(self, data: typing.Any) -> None:
        ...

    def output(self) -> tuple[int, str]:
        ...


class NumericProcessor(DataProcessor):
    def validate(self, data: typing.Any) -> bool:
        self.is_validated = True

    def ingest(self, data: int | float | list[int | float])\
                -> typing.Generator[str, None, None] | str:
        try:
            getattr(self, "is_validated")
        except AttributeError as e:
            print(f"{e}")
        if type(data) == list:
            for num in data:
                yield str(num)
        else:
            yield data


class TextProcessor(DataProcessor):
    ...


class LogProcessor(DataProcessor):
    ...
