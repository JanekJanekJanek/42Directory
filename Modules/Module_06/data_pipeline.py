import typing
from data_processor import DataProcessor, TextProcessor, \
                            NumericProcessor, LogProcessor
from typing import Protocol


class ExportPlugin(Protocol):
    """protocols allow you to specify the expected methods and attributes

        that a class should have to support a given feature
        without requiring explicit inheritance"""

    def process_output(self, data: list[tuple[int, str]]) -> None:
        """constraint for each export plugin"""
        ...


class CsvPlugin:
    def process_output(self, data: list[tuple[int, str]]) -> None:
        csv = ""
        last_idx = len(data) - 1
        for i, item in enumerate(data):
            if i != last_idx:
                csv = csv + item[1] + ","
            else:
                csv = csv + item[1]


class JsonPlugin:
    def process_output(self, data: list[tuple[int, str]]) -> None:
        json = "{"
        last_idx = len(data) - 1
        for i, item in enumerate(data):
            if i != last_idx:
                json += f"item_{item[0]}: {item[1]}, "
            else:
                json = f"item_{item[0]}: {item[1]}" + "}"


class DataStream:
    def __init__(self) -> None:
        self.processors: list[DataProcessor] = []
        self.valid_processors = (TextProcessor, NumericProcessor, LogProcessor)
        self.processed = 0
        self.remaining = 0

    def register_processor(self, proc: DataProcessor) -> None:
        if not isinstance(proc, self.valid_processors):
            return
        if self.processors.count(proc) == 0:
            self.processors.append(proc)

    def process_stream(self, stream: list[typing.Any]) -> None:
        if not len(self.processors) or not len(stream):
            print("No processor found or no data")
            return
        for data in stream:
            correct_proc_found = False
            for processor in self.processors:
                try:
                    if processor.validate(data):
                        correct_proc_found = True
                        processor.ingest(data)
                        break
                except (AttributeError, TypeError):
                    pass
            if not correct_proc_found:
                print("DataStream error - Can't process"
                      f" element in stream: {data}")

    def print_processors_stats(self) -> None:
        print("== DataStream statistics ==")
        if self.processors:
            for processor in self.processors:
                processed = len(processor.processed)
                remaining = processed - processor.output_rank
                print(f"{processor.__class__.__name__}:",
                      f"total {processed} items processed"
                      f", remaining {remaining} on processor")
        else:
            print("No processor found, no data")

    def output_pipeline(self, nb: int, plugin: ExportPlugin) -> None:
        """method, to be used after calling process_stream,

        that will consume nb elements from all registered data processors and
        export them using the provided compatible plugin."""
        for processor in self.processors:
            for _ in range(min(nb, len(processor.processed))):
                plugin.process_output(processor.output())

