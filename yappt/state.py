from dataclasses import dataclass, field
from typing import List, Optional

from .config import STAGES


@dataclass
class HandState:
    # progression
    stage_idx: int = 0

    # per-hand data (can be filled manually or via vision later)
    players: Optional[int] = None
    hole_cards: List[str] = field(default_factory=list)   # e.g. ["As", "9d"]
    board_cards: List[str] = field(default_factory=list)  # e.g. ["A♠","K♦","5♥","2♣","5♣"] or ["As","Kd",...]

    note: str = ""
    starred: bool = False
    saved: bool = False

    @property
    def stage(self) -> str:
        return STAGES[self.stage_idx]

    def next_stage(self) -> None:
        self.stage_idx = min(self.stage_idx + 1, len(STAGES) - 1)

    def prev_stage(self) -> None:
        self.stage_idx = max(self.stage_idx - 1, 0)

    def reset_hand(self) -> None:
        """Reset all per-hand fields but keep app running."""
        self.stage_idx = 0
        self.players = None
        self.hole_cards.clear()
        self.board_cards.clear()
        self.note = ""
        self.starred = False
        self.saved = False

    # Convenience helpers (optional but handy)
    def set_hole(self, c1: str, c2: str) -> None:
        self.hole_cards = [c1, c2]

    def set_board(self, cards: List[str]) -> None:
        self.board_cards = list(cards)

    ui_mode: str = "default"   # default | confirm_hole | confirm_board | note | etc.

    def set_mode(self, mode: str) -> None:
        self.ui_mode = mode

    def clear_mode(self) -> None:
        self.ui_mode = "default"

