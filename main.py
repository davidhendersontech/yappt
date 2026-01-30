import sys
from PySide6 import QtWidgets

from yappt.state import HandState
from yappt.overlay.window import OverlayWindow
from yappt.hotkeys.listener import HotkeyListener
from yappt.hotkeys.bindings import handle_digit_key


def main() -> None:
    app = QtWidgets.QApplication(sys.argv)

    state = HandState()
    win = OverlayWindow(state)
    win.show()

    listener = HotkeyListener(on_digit=lambda n: handle_digit_key(n, state, win))
    listener.start()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()