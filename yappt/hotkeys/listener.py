import threading
from typing import Callable, Optional
from pynput import keyboard


class HotkeyListener:
    """
    Global digit hotkey listener (1–9).
    Calls on_digit(n) from a background thread.
    """
    def __init__(self, on_digit: Callable[[int], None]):
        self.on_digit = on_digit
        self._thread: Optional[threading.Thread] = None

    def start(self) -> None:
        def run():
            def on_press(key):
                try:
                    ch = key.char
                except Exception:
                    return
                if ch and ch.isdigit():
                    self.on_digit(int(ch))

            with keyboard.Listener(on_press=on_press) as listener:
                listener.join()

        self._thread = threading.Thread(target=run, daemon=True)
        self._thread.start()
