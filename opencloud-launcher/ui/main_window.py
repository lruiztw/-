from PySide6.QtWidgets import (
    QApplication,
    QWidget,
    QVBoxLayout,
    QLabel,
    QPushButton,
    QComboBox,
    QProgressBar,
    QHBoxLayout,
    QSpinBox,
    QLineEdit,
)


class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Open Cloud Launcher")
        self.setMinimumSize(920, 580)

        root = QVBoxLayout(self)

        title = QLabel("Open Cloud Launcher")
        title.setObjectName("title")
        root.addWidget(title)

        self.version_selector = QComboBox()
        self.version_selector.addItems(["1.20.1 Vanilla", "1.20.1 Forge", "1.20.1 Fabric"])
        root.addWidget(self.version_selector)

        self.progress = QProgressBar()
        self.progress.setValue(0)
        root.addWidget(self.progress)

        settings_row = QHBoxLayout()
        self.ram = QSpinBox()
        self.ram.setRange(2048, 16384)
        self.ram.setValue(4096)
        settings_row.addWidget(self.ram)

        self.java_path = QLineEdit()
        self.java_path.setPlaceholderText("Java path")
        settings_row.addWidget(self.java_path)
        root.addLayout(settings_row)

        self.status = QLabel("Listo para actualizar")
        root.addWidget(self.status)

        self.play_button = QPushButton("Jugar")
        root.addWidget(self.play_button)
