from data_processor import DataProcessor, TextProcessor, NumericProcessor, LogProcessor
import typing

class DataStream :
    def __init__(self):
        self.processors = []

    def register_processor(self, proc: DataProcessor) -> None:
        if isinstance(proc, DataProcessor):
            self.processors.append(proc)

    def process_stream(self, stream: list[typing.Any]) -> None:
        # TODO analyze each element of the list received as a parameter and send
        # it to the appropriate registered data processor
        if not len(self.processors) or not len(stream):
            raise TypeError("No processor found, no data")
        correct_proc_found = False
        for data in stream:
            for processor in self.processors:
                if processor.validate(data):
                    correct_proc_found = True
                    for data in stream:
                        processor.ingest(data)
            if not correct_proc_found:
                raise TypeError("DataStream error - Can't process"
                            f"element in stream: {data}")

    def print_processors_stats(self) -> None:
        ...
