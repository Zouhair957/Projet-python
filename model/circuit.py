from model.tile import Tile
from constants import TILE_SIZE


from model.road_tile import RoadTile
from model.grass_tile import GrassTile 
from model.dirt_tile import DirtTile
from model.ice_tile import IceTile
from model.sand_tile import SandTile
from model.void_tile import VoidTile 


TILE_MAPPING: dict[str, type[Tile]] = {
    "D": DirtTile,
    "G": GrassTile,
    "I": IceTile,
    "R": RoadTile,
    "S": SandTile,
    "V": VoidTile,
}# Permet de générer nos circuits plus facilement, plus compacte.

def create_tile(char: str, col: int, row: int) -> Tile:
    """La fonction créée un Tile selon la lettre mise en entrée, et la pose aux coordonnées indiquées."""
    tile_type = TILE_MAPPING.get(char, TILE_MAPPING.get("V"))
    return tile_type(col, row)

def circuit_from_json(data: dict) -> "Circuit":
    """La fonction formatte le dictionnaire du fichier json en matrice pour une meilleur utilisation dans les fonctions"""
    import_grid = data["grid"]
    grid = [[create_tile(char, col=col_index,row=row_index) for col_index, char in enumerate(import_data)] for row_index,import_data in enumerate(import_grid)]
    return Circuit(grid=grid,name=data.get("name"),spawn=data.get("spawn"),checkpoint=data.get("checkpoint"),boost=data.get("boost"),lap=data.get("lap"))


class Circuit:

    def __init__(self,  grid: list[list[Tile]],name: str = "", spawn: list[dict[str,int|float]] = None, checkpoint: list[dict[str,int]] = None, boost: list[dict[str,int]] = None, lap: int = None):
        self.grid = grid
        self.rows = len(grid)
        self.cols = len(grid[0]) if grid else 0
        self.name = name
        self.spawn = spawn
        self.checkpoint = checkpoint
        self.boost = boost
        self.lap = lap
        
    def get_tile(self, col: int, row: int) -> Tile | None:
        if 0 <= row < self.rows and 0 <= col < self.cols:
            return self.grid[row][col]
        return None

    def get_tile_at_pixel(self, px: float, py: float) -> Tile | None:
        col = int(px // TILE_SIZE)
        row = int(py // TILE_SIZE)
        return self.get_tile(col, row)

    def pixel_width(self) -> int:
        return self.cols * TILE_SIZE

    def pixel_height(self) -> int:
        return self.rows * TILE_SIZE