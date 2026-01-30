from dataclasses import dataclass
from .config import STAGES


@dataclass
class HandState:
    stage_idx: int = 0

    @property
    def stage(self) -> str:
        return STAGES[self.stage_idx]

    def next_stage(self) -> None:
        self.stage_idx = min(self.stage_idx + 1, len(STAGES) - 1)

    def prev_stage(self) -> None:
        self.stage_idx = max(self.stage_idx - 1, 0)
