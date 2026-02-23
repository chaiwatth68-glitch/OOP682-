import csv
from interfaces.data_source import ILogSource


class CsvLogSource(ILogSource):
    def __init__(self, file_path: str):
        self.file_path = file_path

    def get_logs(self) -> list[str]:
        logs = []

        with open(self.file_path, newline='', encoding='utf-8') as file:
            reader = csv.reader(file)
            for row in reader:
                # รวมแต่ละ column ให้เป็นข้อความบรรทัดเดียว
                logs.append(" | ".join(row))

        return logs