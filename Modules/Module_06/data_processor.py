from typing import Any, Dict
from abc import ABC, abstractmethod


class DataProcessor(ABC):
    def __init__(self):
        self._processed = []
        self._validated = []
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
        else:
            raise ValueError("Processing error: no data left")


class NumericProcessor(DataProcessor):
    def validate(self, data: Any) -> bool:
        self._validated.append(data)
        if isinstance(data, list):
            for i in data:
                if type(i) not in [int, float]:
                    return False
        else:
            return type(data) in [int, float]
        return True

    def ingest(self, data: int | float | list[int | float]) -> None:
        if hasattr(self, "_validated") and self._validated.count(data) > 0:
            if isinstance(data, list):
                for num in data:
                    self._processed.append((self._current_rank, str(num)))
                    self._current_rank += 1
            else:
                self._processed.append((self._current_rank, str(data)))
                self._current_rank += 1
        else:
            raise TypeError("Got exception: Improper numeric data")


class TextProcessor(DataProcessor):
    def validate(self, data: Any) -> bool:
        self._validated.append(data)
        if isinstance(data, list):
            for txt in data:
                if type(txt) is not str:
                    return False
        else:
            return type(data) is str
        return True

    def ingest(self, data: str | list[str]) -> None:
        if hasattr(self, "_validated") and self._validated.count(data) > 0:
            if isinstance(data, list):
                for txt in data:
                    self._processed.append((self._current_rank, str(txt)))
                    self._current_rank += 1
            else:
                self._processed.append((self._current_rank, str(data)))
                self._current_rank += 1
        else:
            raise TypeError("Got exception: Improper textual data")


class LogProcessor(DataProcessor):
    def validate(self, data: Any) -> bool:
        self._validated.append(data)
        if isinstance(data, list):
            for record in data:
                if isinstance(record, Dict):
                    for key, val in record.items():
                        if type(key) is not str or type(val) is not str:
                            return False
        else:
            if isinstance(data, Dict):
                for key, val in data.items():
                    if type(key) is not str or type(val) is not str:
                        return False
        return True

    def ingest(self, data: Dict[str, str] | list[Dict[str, str]]) -> None:
        if hasattr(self, "_validated") and self._validated.count(data) > 0:
            if isinstance(data, list):
                for record in data:
                    try:
                        message = (
                            record["log_level"] + ": " + record["log_message"]
                        )
                        self._processed.append(
                            (self._current_rank, message)
                        )
                        self._current_rank += 1
                    except KeyError as e:
                        print(f"Wrong log keys. {e}")
            else:
                try:
                    message = (
                        data["log_level"] + ": " + data["log_message"]
                    )
                    self._processed.append(
                        (self._current_rank, message)
                    )
                    self._current_rank += 1
                except KeyError as e:
                    print(f"Wrong log keys. {e}")
        else:
            raise TypeError("Got exception: Improper logging data")


def test_numeric_processor() -> None:
    print("== Code Nexus - Data Processor ===\n\nTesting Numeric Processor...")
    data = 42
    num_proc = NumericProcessor()
    print(f"Trying to validate input {data}:",
          f"{num_proc.validate(data)}")
    data = "Hello"
    print(f"Trying to validate input {data}:",
          f"{num_proc.validate(data)}")
    not_validated = "fuu"
    print(f"Test invalid ingestion of string {data} without prior validation:")
    try:
        num_proc.ingest(not_validated)
    except TypeError as e:
        print(f"{e}")
    num_list = [1, 2, 3]
    float_list = [42.42, 67.67]
    print(f"Processing data: {num_list + float_list}\nExtracting all values")
    num_proc.validate(num_list)
    num_proc.validate(float_list)
    try:
        num_proc.ingest(num_list)
        num_proc.ingest(float_list)
        print("initial data storage: ", num_proc._processed)
        for _ in range(len(num_list + float_list)):
            no, num = num_proc.output()
            print(f"Numeric value {no}: {num}\n"
                  f"Current storage: {num_proc._processed}")
    except (TypeError, ValueError) as e:
        print(f"{e}")


def test_text_processor() -> None:
    print("\nTesting Text Processor...")
    data = 42
    txt_proc = TextProcessor()
    print(f"Trying to validate input {data}:",
          f"{txt_proc.validate(data)}")
    txt_list = ["42", "War", "Saw"]
    print(f"Processing data: {txt_list}\nExtracting 4 values")
    txt_proc.validate(txt_list)
    try:
        txt_proc.ingest(txt_list)
        print("initial data storage: ", txt_proc._processed)
        for _ in range(4):
            no, num = txt_proc.output()
            print(f"Text value {no}: {num}")
    except (TypeError, ValueError) as e:
        print(f"{e}")


def test_log_processor():
    print("\nTesting Log Processor...")
    data = 42
    log_proc = LogProcessor()
    print(f"Trying to validate input {data}:",
          f"{log_proc.validate(data)}")
    log_list = [{"log_level": "NOTICE", "log_message": "Connection to server"},
                {"log_level": "ERROR", "log_message": "Unauthorized access!!"}]
    log = {"log_level": "WARNING", "log_message": "He adds salt to ice cream"}
    print(f"Processing data: {log_list}\nExtracting 4 values")
    log_proc.validate(log_list)
    log_proc.validate(log)
    try:
        log_proc.ingest(log_list)
        log_proc.ingest(log)
        print("initial data storage: ", log_proc._processed)
        for _ in range(4):
            no, num = log_proc.output()
            print(f"Text value {no}: {num}")
    except (ValueError, TypeError) as e:
        print(f"{e}!")


def main() -> None:
    test_numeric_processor()
    test_text_processor()
    test_log_processor()


if __name__ == "__main__":
    main()
