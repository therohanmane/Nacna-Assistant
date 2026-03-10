import sys
import math
from PySide6.QtWidgets import QApplication, QMainWindow, QLabel, QVBoxLayout, QWidget, QTextEdit
from PySide6.QtCore import Qt, QTimer, QPoint, Signal, Slot
from PySide6.QtGui import QPainter, QColor, QFont, QPen

class ArcReactorLabel(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setFixedSize(200, 200)
        self.pulse = 0
        self.pulse_dir = 1
        
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update_pulse)
        self.timer.start(50)  # 20 FPS

        self.color = QColor(0, 255, 255, 200) # Cyan blue like jarvis

    def set_active(self, active):
        if active:
            self.color = QColor(0, 255, 0, 200) # Green when actively listening/processing
        else:
            self.color = QColor(0, 255, 255, 200) # Cyan when passive

    def update_pulse(self):
        self.pulse += 5 * self.pulse_dir
        if self.pulse >= 50:
            self.pulse_dir = -1
        elif self.pulse <= 0:
            self.pulse_dir = 1
        self.update()

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)
        
        center = QPoint(100, 100)
        base_radius = 60
        pulse_radius = base_radius + self.pulse
        
        # Draw outer pulse ring
        pen = QPen(self.color)
        pen.setWidth(2)
        painter.setPen(pen)
        painter.drawEllipse(center, pulse_radius, pulse_radius)
        
        # Draw inner solid core
        core_color = QColor(self.color)
        core_color.setAlpha(150 + self.pulse * 2)
        painter.setBrush(core_color)
        painter.setPen(Qt.NoPen)
        painter.drawEllipse(center, base_radius, base_radius)

class JarvisDashboard(QMainWindow):
    def __init__(self):
        super().__init__()
        
        self.setWindowTitle("JARVIS Hologram")
        self.setFixedSize(400, 500)
        
        # Make the window frameless and translucent
        self.setWindowFlags(Qt.FramelessWindowHint | Qt.WindowStaysOnTopHint)
        self.setAttribute(Qt.WA_TranslucentBackground)

        # Main layout
        self.central_widget = QWidget()
        self.setCentralWidget(self.central_widget)
        self.layout = QVBoxLayout(self.central_widget)
        self.layout.setAlignment(Qt.AlignCenter)

        # JARVIS Name / Status Label
        self.status_label = QLabel("JARVIS ONLINE")
        self.status_label.setFont(QFont("Arial", 16, QFont.Bold))
        self.status_label.setStyleSheet("color: #00FFFF;")
        self.status_label.setAlignment(Qt.AlignCenter)
        self.layout.addWidget(self.status_label)

        # Arc Reactor (Visualizer)
        self.reactor = ArcReactorLabel()
        self.layout.addWidget(self.reactor, alignment=Qt.AlignCenter)

        # Transcript Log
        self.log = QTextEdit()
        self.log.setReadOnly(True)
        self.log.setStyleSheet("background-color: transparent; color: #00FFFF; border: none; font-size: 14px;")
        self.layout.addWidget(self.log)

        # Allows dragging the frameless window
        self.drag_pos = QPoint()

    @Slot(str)
    def update_status(self, status):
        """Update top label text."""
        self.status_label.setText(status.upper())
        if "LISTENING" in status.upper() or "PROCESSING" in status.upper():
            self.reactor.set_active(True)
        else:
            self.reactor.set_active(False)

    @Slot(str, str)
    def add_log(self, author, text):
        """Add text to transcript."""
        color = "#00FF00" if author == "Jarvis" else "#FFFFFF"
        html = f"<b><span style='color:{color}'>{author}:</span></b> {text}"
        self.log.append(html)
        self.log.verticalScrollBar().setValue(self.log.verticalScrollBar().maximum())

    # Mouse events to allow dragging the frameless window
    def mousePressEvent(self, event):
        if event.button() == Qt.LeftButton:
            self.drag_pos = event.globalPosition().toPoint() - self.frameGeometry().topLeft()

    def mouseMoveEvent(self, event):
        if event.buttons() == Qt.LeftButton:
            self.move(event.globalPosition().toPoint() - self.drag_pos)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = JarvisDashboard()
    window.show()
    sys.exit(app.exec())
