from PySide6.QtWidgets import QApplication
from services.file_source import FileLogSource
from services.mock_source import MockLogSource
from ui.main_window import MainWindow
from challenge.csv_log import CsvLogSource

if __name__ == "__main__":
    app = QApplication([])
    log = MockLogSource()
    file_path = "logs/voters.csv"

    if file_path.endswith(".csv"):
        log = CsvLogSource(file_path)
    else:
        log = FileLogSource(file_path)
    viewer = MainWindow(log)
    viewer.show()
    app.exec()
