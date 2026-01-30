import sys
import threading
from PySide6 import QtCore, QtWidgets
from pynput import keyboard

STAGE = 0
STAGES = ["PRE-FLOP", "FLOP", "TURN", "RIVER", "RESULT"]

class Overlay(QtWidgets.QWidget):
    def __init__(self):
        super().__init__()
        self.drag_pos = None
        self.setWindowFlags(
            QtCore.Qt.FramelessWindowHint |
            QtCore.Qt.WindowStaysOnTopHint |
            QtCore.Qt.Tool
        )

        self.label = QtWidgets.QLabel(self)
        self.label.setAlignment(QtCore.Qt.AlignCenter)
        self.label.setStyleSheet("""
            QLabel {
                background: rgba(20,20,20,220);
                color: white;
                padding: 10px;
                font-size: 14px;
                border-radius: 6px;
            }
        """)

        self.setFixedSize(260, 50)
        self.update_text()

    def update_text(self):
        self.label.setText(f"YAPPT — {STAGES[STAGE]}")

    def mousePressEvent(self, event):
        if event.button() == QtCore.Qt.LeftButton:
            self.drag_pos = event.globalPosition().toPoint()

    def mouseMoveEvent(self, event):
        if self.drag_pos:
            delta = event.globalPosition().toPoint() - self.drag_pos
            self.move(self.pos() + delta)
            self.drag_pos = event.globalPosition().toPoint()

    def mouseReleaseEvent(self, event):
        self.drag_pos = None


def start_hotkeys(overlay):
    def on_press(key):
        global STAGE
        try:
            if key.char and key.char.isdigit():
                n = int(key.char)
                if n == 3:
                    STAGE = min(STAGE + 1, len(STAGES) - 1)
                    overlay.update_text()
                elif n == 4:
                    STAGE = max(STAGE - 1, 0)
                    overlay.update_text()
        except:
            pass

    with keyboard.Listener(on_press=on_press) as listener:
        listener.join()


app = QtWidgets.QApplication(sys.argv)
overlay = Overlay()
overlay.show()

threading.Thread(target=start_hotkeys, args=(overlay,), daemon=True).start()

sys.exit(app.exec())
