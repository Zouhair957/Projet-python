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
    """Choisit le type de tuile à créer à partir du caractère reçu et lui attribue sa position dans la grille."""

    tile_type = TILE_MAPPING.get(char, TILE_MAPPING.get("V"))
    return tile_type(col, row)

def circuit_from_json(data: dict) -> "Circuit":
    """Transforme les informations récupérées dans le fichier JSON en un circuit utilisable par le jeu."""

    import_grid = data["grid"]
    # Conversion de "Lettre" -> [Tile]
    grid = [[create_tile(char, col=col_index,row=row_index) for col_index, char in enumerate(import_data)] for row_index,import_data in enumerate(import_grid)]
    return Circuit(grid=grid,name=data.get("name"),spawn=data.get("spawn"),checkpoint=data.get("checkpoint"),boost=data.get("boost"),lap=data.get("lap"))


class Circuit:

    def __init__(self,  grid: list[list[Tile]],name: str = "", spawn: list[dict[str,int|float]] = None, checkpoint: list[dict[str,int]] = None, boost: list[dict[str,int]] = None, lap: int = None):
        """Initialise un circuit avec sa grille, son nom et les informations nécessaires au déroulement de la course."""
        
        self.grid = grid
        self.rows = len(grid)
        self.cols = len(grid[0]) if grid else 0
        self.name = name
        self.spawn = spawn
        self.checkpoint = checkpoint
        self.boost = boost
        self.lap = lap
        
    def get_tile(self, col: int, row: int) -> Tile | None:
        """Récupère la tuile correspondant à une position dans la grille. Renvoie None si cette position n'existe pas."""

        if 0 <= row < self.rows and 0 <= col < self.cols:
            return self.grid[row][col]
        return None

    def get_tile_at_pixel(self, px: float, py: float) -> Tile | None:
        """À partir d'une position en pixels, retrouve la tuile correspondante dans la grille du circuit."""

        col = int(px // TILE_SIZE)
        row = int(py // TILE_SIZE)
        return self.get_tile(col, row)

    def pixel_width(self) -> int:
        """Renvoie la largeur du circuit en pixels en fonction du nombre de colonnes."""
        return self.cols * TILE_SIZE

    def pixel_height(self) -> int:
        """Détermine la hauteur totale du circuit en pixels à partir du nombre de lignes."""

        return self.rows * TILE_SIZE