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
        return type(data) in [int, float, list[int | float]]

    def ingest(self, data: int | float | list[int | float])\
                -> typing.Generator[str, None, None] | tuple[int, str]:
        if self.validate(data):
            self._data = data
            if type(data) == list[int | float]:
                self.output()
            else:
                yield data, str(data)
        else:
            raise TypeError("Got exception: Improper numeric data")

    def output(self, data: int | float | list[int | float])\
                -> typing.Generator[tuple[int, str], None, None]:
        for num in self._data:
            yield num, str(num)

class TextProcessor(DataProcessor):
    ...


class LogProcessor(DataProcessor):
    ...


def main() -> None:
    print("== Code Nexus - Data Processor ===\n\nTesting Numeric Processor...")
    data = 42
    numeric_processor = NumericProcessor()
    print(f"Trying to validate input {data}:",
          f"{numeric_processor.validate(data)}")
    data = "Hello"
    print(f"Trying to validate input {data}:",
          f"{numeric_processor.validate(data)}")
    not_validated = "fuu"
    print(f"Test invalid ingestion of string {data} without prior validation:")
    try:
        next(numeric_processor.ingest(not_validated))
    except TypeError as e:
        print(f"{e}")
    # TODO below not finished
    num_list = [1, 2, 3, 4, 5]
    print(f"Processing data: {num_list}\nExtracting 3 values")
    values = numeric_processor.ingest
    for i in range(4):
        print(f"Numeric value {i}: {next(numeric_processor)}")
if __name__ == "__main__":
    main()
