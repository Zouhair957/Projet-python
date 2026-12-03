WINDOW_WIDTH = 1024
WINDOW_HEIGHT = 768
FPS = 60

TILE_SIZE = 64
GRID_COLS = 16
GRID_ROWS = 12
NB_CIRCUIT = 4


CAR_ACCELERATION = 0.20
CAR_MAX_SPEED = 8.0 
CAR_MAX_REVERSE = -2.5 
AIR_FRICTION = 0.98
CAR_WIDTH = 30
CAR_HEIGHT = 50
# Facteur global d'adhérence appliqué à tous les terrains
DRIFT_THRESHOLD = 0.5
# Vitesse latérale à partir de laquelle la voiture est considérée en dérapage
GRIP_SCALE = 0.87

class GameState:
    MENU = "menu"
    RACING = "racing"
    CIRCUIT_SELECTION = "circuit"
    VICTORY = "victory"


# --- Couleurs UI ---
COLOR_BG = (15, 15, 25)
COLOR_TEXT = (240, 240, 240)
COLOR_ACCENT = (255, 200, 0)
COLOR_PANEL = (30, 30, 50)
COLOR_PANEL_BORDER = (60, 60, 100)
