from PySide6 import QtCore, QtWidgets
from .styles import LABEL_QSS
from yappt.state import HandState

LEFT, RIGHT, TOP, BOTTOM = 1, 2, 4, 8


class OverlayWindow(QtWidgets.QWidget):
    """
    Frameless always-on-top overlay:
    - Drag anywhere to move
    - Resize by dragging edges/corners
    - Thread-safe refresh + quit via Qt signals
    """
    EDGE = 10  # px resize grab zone

    request_refresh = QtCore.Signal()
    request_quit = QtCore.Signal()

    def __init__(self, state: HandState):
        super().__init__()
        self.state = state

        self.setWindowFlags(
            QtCore.Qt.FramelessWindowHint
            | QtCore.Qt.WindowStaysOnTopHint
            | QtCore.Qt.Tool
        )
        self.setMinimumSize(220, 44)
        self.resize(360, 70)

        layout = QtWidgets.QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)

        self.label = QtWidgets.QLabel()
        self.label.setAlignment(QtCore.Qt.AlignCenter)
        self.label.setStyleSheet(LABEL_QSS)
        layout.addWidget(self.label)

        # drag/resize state
        self._dragging = False
        self._resizing = False
        self._resize_edges = 0
        self._press_global = QtCore.QPoint()
        self._start_geom = QtCore.QRect()

        # thread-safe hooks
        self.request_refresh.connect(self.refresh)
        self.request_quit.connect(QtWidgets.QApplication.quit)

        self.refresh()

    def refresh(self) -> None:
        self.label.setText(f"YAPPT — {self.state.stage}   (3 next / 4 back / 9 quit)")

    # ----- edge hit-test helpers -----
    def _hit_test_edges(self, pos: QtCore.QPoint) -> int:
        r = self.rect()
        e = self.EDGE
        edges = 0
        if pos.x() <= e:
            edges |= LEFT
        if pos.x() >= r.width() - e:
            edges |= RIGHT
        if pos.y() <= e:
            edges |= TOP
        if pos.y() >= r.height() - e:
            edges |= BOTTOM
        return edges

    def _cursor_for_edges(self, edges: int):
        if edges in (LEFT, RIGHT):
            return QtCore.Qt.SizeHorCursor
        if edges in (TOP, BOTTOM):
            return QtCore.Qt.SizeVerCursor
        if edges in (TOP | LEFT, BOTTOM | RIGHT):
            return QtCore.Qt.SizeFDiagCursor
        if edges in (TOP | RIGHT, BOTTOM | LEFT):
            return QtCore.Qt.SizeBDiagCursor
        return QtCore.Qt.ArrowCursor

    # ----- mouse events -----
    def mousePressEvent(self, event):
        if event.button() != QtCore.Qt.LeftButton:
            return

        self._press_global = event.globalPosition().toPoint()
        self._start_geom = self.geometry()

        edges = self._hit_test_edges(event.position().toPoint())
        if edges:
            self._resizing = True
            self._resize_edges = edges
        else:
            self._dragging = True

    def mouseMoveEvent(self, event):
        pos = event.position().toPoint()

        # cursor hint when idle
        if not self._dragging and not self._resizing:
            edges = self._hit_test_edges(pos)
            self.setCursor(self._cursor_for_edges(edges))

        if not (self._dragging or self._resizing):
            return

        delta = event.globalPosition().toPoint() - self._press_global
        g = QtCore.QRect(self._start_geom)

        if self._dragging:
            self.move(g.topLeft() + delta)
            return

        # resizing
        min_w, min_h = self.minimumWidth(), self.minimumHeight()

        if self._resize_edges & LEFT:
            new_left = g.left() + delta.x()
            new_left = min(new_left, g.right() - (min_w - 1))
            g.setLeft(new_left)

        if self._resize_edges & RIGHT:
            new_right = g.right() + delta.x()
            new_right = max(new_right, g.left() + (min_w - 1))
            g.setRight(new_right)

        if self._resize_edges & TOP:
            new_top = g.top() + delta.y()
            new_top = min(new_top, g.bottom() - (min_h - 1))
            g.setTop(new_top)

        if self._resize_edges & BOTTOM:
            new_bottom = g.bottom() + delta.y()
            new_bottom = max(new_bottom, g.top() + (min_h - 1))
            g.setBottom(new_bottom)

        self.setGeometry(g)

    def mouseReleaseEvent(self, event):
        self._dragging = False
        self._resizing = False
        self._resize_edges = 0
