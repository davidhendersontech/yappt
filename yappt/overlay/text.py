from typing import Dict
from yappt.state import HandState

# What the overlay says per stage (easy to tweak)
STAGE_LABEL: Dict[str, str] = {
    "PRE-FLOP": "PRE-FLOP",
    "FLOP": "FLOP",
    "TURN": "TURN",
    "RIVER": "RIVER",
    "RESULT": "RESULT",
}

STAGE_DESC: Dict[str, str] = {
    "PRE-FLOP": "Hole cards dealt",
    "FLOP": "Three cards on board",
    "TURN": "Fourth board card",
    "RIVER": "Final board card",
    "RESULT": "Hand complete",
}

# One place to change the overlay body line(s)
def render_body(state: HandState) -> str:
    stage = state.stage
    label = STAGE_LABEL.get(stage, stage)
    desc = STAGE_DESC.get(stage, "")
    return f"{label} · {desc}".strip(" ·")
