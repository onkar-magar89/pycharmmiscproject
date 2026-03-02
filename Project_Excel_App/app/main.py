import sys
from PySide6.QtWidgets import QApplication, QMainWindow, QTableView
from app.model import SheetModel


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Excel Like Sheet")

        self.table = QTableView()
        self.model = SheetModel(rows=1000, columns=10)
        self.table.setModel(self.model)

        self.setCentralWidget(self.table)

        self.table.verticalScrollBar().valueChanged.connect(self.check_scroll_position)

    def check_scroll_position(self, value):
        scrollbar = self.table.verticalScrollBar()

        # If user scrolls near bottom (within 20 units)
        if value > scrollbar.maximum() - 20:
            if self.model._rows < 10000:  # limit max rows
                self.model.load_more_rows(1000)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.resize(900, 600)
    window.show()
    sys.exit(app.exec())