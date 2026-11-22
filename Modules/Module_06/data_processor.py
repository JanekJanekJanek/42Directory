from typing import Any
from abc import ABC, abstractmethod


class DataProcessor(ABC):
    def __init__(self):
        self._processed = []
        self._validated = False
        self._current_rank = 0
        self._output_rank = 0
    @abstractmethod
    def validate(self, data: Any) -> bool:
        ...

    @abstractmethod
    def ingest(self, data: Any) -> None:
        ...

    def output(self) -> tuple[int, str]:
        if self._processed:
            rank = self._output_rank
            value = self._processed[0][1]
            self._processed.pop(0)
            self._output_rank += 1
            return rank, value
        print("No data left")


class NumericProcessor(DataProcessor):
    def validate(self, data: Any) -> bool:
        self._validated = True
        if type(data) == list:
            for i in data:
                if type(i) not in [int, float]:
                    return False
        else:
            return type(data) in [int, float]
        return True

    def ingest(self, data: int | float | list[int | float]) -> None:
        if hasattr(self, "_validated") and self.validate(data):
            self._validated = False
            if type(data) == list:
                for num in data:
                    self._processed.append((self._current_rank, str(num)))
                    self._current_rank += 1
            else:
                self._processed.append((self._current_rank, str(data)))
                self._current_rank += 1
        else:
            raise TypeError("Got exception: Improper numeric data")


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
        numeric_processor.ingest(not_validated)
    except TypeError as e:
        print(f"{e}")
    num_list = [1, 2, 3, 4, 5]
    print(f"Processing data: {num_list}\nExtracting 3 values")
    print("validation done?", numeric_processor._validated)
# TODO improve _validated to reset after passing new dat
    if numeric_processor.validate(num_list):
        print("validation done?", numeric_processor._validated)
        numeric_processor.ingest(num_list)
    print(numeric_processor._processed)
    for _ in range(len(num_list)):
        no, num = numeric_processor.output()
        print(f"Numeric value {no}: {num}")
if __name__ == "__main__":
    main()
