from PySide6.QtCore import QAbstractTableModel, Qt, QModelIndex


class SheetModel(QAbstractTableModel):
    def __init__(self, rows=1000, columns=10):
        super().__init__()
        self._rows = rows
        self._columns = columns

    def rowCount(self, parent=QModelIndex()):
        return self._rows

    def columnCount(self, parent=QModelIndex()):
        return self._columns

    def data(self, index, role=Qt.DisplayRole):
        if role == Qt.DisplayRole:
            return f"Row {index.row()} Col {index.column()}"
        return None

    def load_more_rows(self, count=1000):
        start_row = self._rows
        end_row = self._rows + count - 1

        self.beginInsertRows(QModelIndex(), start_row, end_row)
        self._rows += count
        self.endInsertRows()

    def headerData(self, section, orientation, role=Qt.DisplayRole):
        if role == Qt.DisplayRole:
            if orientation == Qt.Horizontal:
                return chr(65 + section)  # A, B, C...
            else:
                return str(section + 1)  # 1, 2, 3...
        return None

    def flags(self, index):
        return Qt.ItemIsSelectable | Qt.ItemIsEnabled | Qt.ItemIsEditable

    def setData(self, index, value, role=Qt.EditRole):
        if role == Qt.EditRole:
            return True
        return False