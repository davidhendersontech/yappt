from yappt.state import HandState
from yappt.overlay.window import OverlayWindow


def handle_digit_key(n: int, state: HandState, win: OverlayWindow) -> None:
    # 3 = next stage
    if n == 1:
        state.next_stage()
        win.request_refresh.emit()
        return

    # 4 = previous stage
    if n == 2:
        state.prev_stage()
        win.request_refresh.emit()
        return

    # 9 = quit (must be done on UI thread via signal)
    if n == 9:
        win.request_quit.emit()
        return

    # 1,2,5,6,7,8 reserved for future features (capture, rescan, save, note, tags)
    return
