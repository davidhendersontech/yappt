from yappt.config import BACKGROUND_ALPHA, ROUNDING_RADIUS

LABEL_QSS = f"""
QLabel {{
  background: rgba(20, 20, 20, {BACKGROUND_ALPHA});
  color: white;
  padding: 10px;
  font-size: 14px;
  border-radius: {ROUNDING_RADIUS}px;
}}
"""
