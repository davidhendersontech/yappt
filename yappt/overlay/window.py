# yappt/overlay/window.py
from PySide6 import QtCore, QtWidgets

from yappt.state import HandState
from yappt.overlay.text import render_info, render_body, render_hint
from yappt.config import ALPHA, BOX_RGB, DIVIDER_RGB

LEFT, RIGHT, TOP, BOTTOM = 1, 2, 4, 8


def rgba(rgb, a: int) -> str:
    r, g, b = rgb
    a = max(0, min(255, int(a)))
    return f"rgba({r}, {g}, {b}, {a})"


class OverlayWindow(QtWidgets.QWidget):
    EDGE = 10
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

        # Transparent window background (main "canvas")
        self.setAttribute(QtCore.Qt.WA_TranslucentBackground, True)

        self.setMinimumSize(260, 60)
       

        layout = QtWidgets.QVBoxLayout(self)
        layout.setContentsMargins(0, 6, 0, 6)
        layout.setSpacing(0)

        # Info row
        self.info = QtWidgets.QLabel()
        self.info.setAlignment(QtCore.Qt.AlignCenter)
        self.info.setStyleSheet(f"""
            QLabel {{
                background: {rgba(BOX_RGB, ALPHA.get("info_box", 170))};
                color: white;
                padding: 6px;
                font-size: 13px;
            }}
        """)
        layout.addWidget(self.info)

        # Divider line
        self.divider = QtWidgets.QFrame()
        self.divider.setFixedHeight(1)
        self.divider.setStyleSheet(f"""
            QFrame {{
                background: {rgba(DIVIDER_RGB, ALPHA.get("divider", 90))};
            }}
        """)
        layout.addWidget(self.divider)

        # Body row
        self.body = QtWidgets.QLabel()
        self.body.setAlignment(QtCore.Qt.AlignCenter)
        self.body.setStyleSheet(f"""
            QLabel {{
                background: {rgba(BOX_RGB, ALPHA.get("body_box", 130))};
                color: white;
                padding: 6px;
                font-size: 13px;
            }}
        """)
        self.body.setWordWrap(True)
        self.body.setSizePolicy(
            QtWidgets.QSizePolicy.Expanding,
            QtWidgets.QSizePolicy.Preferred,
        )
        layout.addWidget(self.body)

        # divider between body and hint
        self.divider_hint = QtWidgets.QFrame()
        self.divider_hint.setFixedHeight(1)
        self.divider_hint.setStyleSheet(f"""
            QFrame {{
                background: {rgba(DIVIDER_RGB, ALPHA.get("divider", 90))};
            }}
        """)
        layout.addWidget(self.divider_hint)

        # hint row (keybind cheatsheet)
        self.hint = QtWidgets.QLabel()
        self.hint.setAlignment(QtCore.Qt.AlignCenter)
        self.hint.setStyleSheet(f"""
            QLabel {{
                background: {rgba(BOX_RGB, ALPHA.get("hint_box", 120))};
                color: white;
                padding: 6px;
                font-size: 11px;
            }}
        """)

        self.hint.setWordWrap(True)
        self.hint.setSizePolicy(
            QtWidgets.QSizePolicy.Expanding,
            QtWidgets.QSizePolicy.Preferred,
        )

        layout.addWidget(self.hint)


        # drag/resize state
        self._dragging = False
        self._resizing = False
        self._resize_edges = 0
        self._press_global = QtCore.QPoint()
        self._start_geom = QtCore.QRect()

        self.request_refresh.connect(self.refresh)
        self.request_quit.connect(QtWidgets.QApplication.quit)
        self.move_to_top_right()
        self.refresh()

    def refresh(self) -> None:
        self.info.setText(render_info(self.state))#head 
        self.body.setText(render_body(self.state)) # body
        self.hint.setText(render_hint(self.state))
        

    # ----- resize helpers -----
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

    # move to top right on launch
    def move_to_top_right(self, margin: int = 12) -> None:
        screen = QtWidgets.QApplication.primaryScreen()
        if not screen:
                return

        geo = screen.availableGeometry()
        x = geo.right() - self.width() - margin
        y = geo.top() + margin
        self.move(x, y)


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

        min_w, min_h = self.minimumWidth(), self.minimumHeight()

        if self._resize_edges & LEFT:
            g.setLeft(min(g.left() + delta.x(), g.right() - (min_w - 1)))
        if self._resize_edges & RIGHT:
            g.setRight(max(g.right() + delta.x(), g.left() + (min_w - 1)))
        if self._resize_edges & TOP:
            g.setTop(min(g.top() + delta.y(), g.bottom() - (min_h - 1)))
        if self._resize_edges & BOTTOM:
            g.setBottom(max(g.bottom() + delta.y(), g.top() + (min_h - 1)))

        self.setGeometry(g)

    def mouseReleaseEvent(self, event):
        self._dragging = False
        self._resizing = False
        self._resize_edges = 0
