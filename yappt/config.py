# yappt/config.py
STAGES = ["PRE-FLOP", "FLOP", "TURN", "RIVER", "RESULT"]

# ---- Transparency knobs (0–255 alpha) ----
ALPHA = {
    "window": 0,        # 0 = fully transparent window background
    "info_box": 170,    # top row background alpha
    "body_box": 130,    # bottom row background alpha
    "hint_box": 130,
    "divider": 90,      # divider line alpha
}

# Base RGB used for all boxes (keep consistent)
BOX_RGB = (20, 20, 20)
DIVIDER_RGB = (255, 255, 255)

# ---- Hotkeys (doc only) ----
# 3 = next stage
# 4 = previous stage
# 9 = quit
