# yappt/overlay/text.py
from yappt.state import HandState

STAGE_LABEL = {
    "PRE-FLOP": "PRE-FLOP",
    "FLOP": "FLOP",
    "TURN": "TURN",
    "RIVER": "RIVER",
    "RESULT": "RESULT",
}

STAGE_DESC = {
    "PRE-FLOP": "Hole cards dealt",
    "FLOP": "Three cards on board",
    "TURN": "SAY YE PRAYERS",
    "RIVER": "Final board card",
    "RESULT": "Hand complete",
}

HINTS_DEFAULT = [
    "1 ▶ next round",
    "2 …",
    "3 …",
    "9 ✖ quit",
]

HINTS_CONFIRM_HOLE = [
    "1 ✓ confirm hole cards",
    "2 ↺ rescan",
    "3 ✎ edit manually",
    "9 ✖ cancel",
]

HINTS_CONFIRM_BOARD = [
    "1 ✓ confirm board",
    "2 ↺ rescan",
    "3 ✎ edit manually",
    "9 ✖ cancel",
]

HINTS_BY_MODE = {
    "default": HINTS_DEFAULT,
    "confirm_hole": HINTS_CONFIRM_HOLE,
    "confirm_board": HINTS_CONFIRM_BOARD,
}




def render_info(state: HandState) -> str:
    # Top bar copy lives here now
    stage = state.stage
    label = STAGE_LABEL.get(stage, stage)
    desc = STAGE_DESC.get(stage, "")
    return f"YAPPT | {label}".strip(" ·")


def render_body(state: HandState) -> str:
    stage = state.stage
    desc = STAGE_DESC.get(stage, "")

    lines = []
    if desc:
        lines.append(f"☆ : {''.join(desc)}")

    # Next line: your hole cards
    if state.hole_cards:
        lines.append(f"Hero: {' '.join(state.hole_cards)}")
    else:
        lines.append("Hero: No Cards")
    if state.hole_cards:
        lines.appen(f"Board: {''.join(state.hole_cards)}")
    else:
        lines.append("Board: No cards ")
    

    return "\n".join(lines)

def render_hint(state: HandState) -> str:
    lines = HINTS_BY_MODE.get(getattr(state, "ui_mode", "default"), HINTS_DEFAULT)
    return "   ".join(lines)  # one-line HUD style

    
