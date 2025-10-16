from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QLabel, QPushButton, QHBoxLayout
from PyQt5.QtCore import QTimer, Qt
import sys, time

class Stopwatch(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Stoppuhr")
        self.setGeometry(200, 200, 350, 200)
        self.setStyleSheet("background-color: #f7f7f7;")

        # Statusvariablen
        self.running = False
        self.start_time = 0
        self.elapsed = 0

        # Layouts
        layout = QVBoxLayout()
        button_layout = QHBoxLayout()

        # Zeit-Anzeige
        self.label = QLabel("00:00:00.00", self)
        self.label.setAlignment(Qt.AlignCenter)
        self.label.setStyleSheet("font-size: 40px; color: #222;")
        layout.addWidget(self.label)

        # Buttons
        self.start_button = QPushButton("Start")
        self.start_button.setStyleSheet("background-color: #28a745; color: white; font-size: 16px; padding: 8px;")
        self.start_button.clicked.connect(self.start)

        self.stop_button = QPushButton("Stop")
        self.stop_button.setStyleSheet("background-color: #dc3545; color: white; font-size: 16px; padding: 8px;")
        self.stop_button.clicked.connect(self.stop)

        self.reset_button = QPushButton("Reset")
        self.reset_button.setStyleSheet("background-color: #6c757d; color: white; font-size: 16px; padding: 8px;")
        self.reset_button.clicked.connect(self.reset)

        # Buttons hinzufügen
        button_layout.addWidget(self.start_button)
        button_layout.addWidget(self.stop_button)
        button_layout.addWidget(self.reset_button)
        layout.addLayout(button_layout)

        self.setLayout(layout)

        # Timer zur Aktualisierung der Anzeige
        self.timer = QTimer()
        self.timer.timeout.connect(self.update_time)
        self.timer.start(50)  # alle 50 ms

    def update_time(self):
        if self.running:
            self.elapsed = time.time() - self.start_time
            hours, rem = divmod(self.elapsed, 3600)
            minutes, seconds = divmod(rem, 60)
            milliseconds = int((seconds - int(seconds)) * 100)
            self.label.setText(f"{int(hours):02}:{int(minutes):02}:{int(seconds):02}.{milliseconds:02}")

    def start(self):
        if not self.running:
            self.start_time = time.time() - self.elapsed
            self.running = True

    def stop(self):
        if self.running:
            self.elapsed = time.time() - self.start_time
            self.running = False

    def reset(self):
        self.running = False
        self.elapsed = 0
        self.label.setText("00:00:00.00")

# App starten
app = QApplication(sys.argv)
window = Stopwatch()
window.show()
sys.exit(app.exec_())