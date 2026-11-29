from data_processor import DataProcessor, TextProcessor, \
                            NumericProcessor, LogProcessor
import typing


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


def main() -> None:
    print("=== Code Nexus - Data Stream ==\n")

    print("Initialize Data Stream...\n== DataStream statistics ==")
    data_stream = DataStream()
    try:
        data_stream.process_stream([])
    except TypeError as e:
        print(f"{e}")

    print("\nRegistering Numeric Processor")
    n_proc = NumericProcessor()
    data_stream.register_processor(n_proc)
    data_batch = ['Hello world', [3.14, -1, 2.71],
                  [{'log_level': 'WARNING', 'log_message': 'Telnet access!'
                   ' Use ssh instead'},
                   {'log_level': 'INFO',
                    'log_message': 'User wil is connected'}],
                  42, ['Hi', 'five']]
    data_stream.process_stream(data_batch)
    data_stream.print_processors_stats()

    print("\nRegistering other data processors")
    t_proc = TextProcessor()
    l_proc = LogProcessor()
    data_stream.register_processor(t_proc)
    data_stream.register_processor(l_proc)
    print("Sending the same batch again")
    data_stream.process_stream(data_batch)
    data_stream.print_processors_stats()

    print("Consume some elements from the data processors:",
          "Numeric 3, Text 2, Log 1")
    for _ in range(3):
        (n_proc.output())
    for _ in range(2):
        t_proc.output()
    l_proc.output()
    data_stream.print_processors_stats()


if __name__ == "__main__":
    main()
