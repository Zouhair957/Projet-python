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
    """Crée une instance de tuile selon la lettre fournie et ses coordonnées.

    Parameters
    ----------
    char : str
        Caractère identifiant le type de terrain ('D', 'G', 'I', 'R', 'S', 'V').
    col : int
        Indice de colonne de la tuile dans la grille.
    row : int
        Indice de ligne de la tuile dans la grille.

    Returns
    -------
    Tile
        L'objet tuile correspondant au caractère donné (VoidTile par défaut).
    """
    tile_type = TILE_MAPPING.get(char, TILE_MAPPING.get("V"))
    return tile_type(col, row)

def circuit_from_json(data: dict) -> "Circuit":
    """Formate le dictionnaire issu du fichier JSON en une instance de Circuit.

    Parameters
    ----------
    data : dict
        Dictionnaire contenant la grille et les métadonnées d'un circuit.

    Returns
    -------
    Circuit
        L'instance de Circuit construite à partir des données JSON.
    """    
    import_grid = data["grid"]
    # Conversion de "Lettre" -> [Tile]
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
        """Retourne la tuile située aux coordonnées de grille demandées.

        Parameters
        ----------
        col : int
            Indice de colonne dans la grille.
        row : int
            Indice de ligne dans la grille.

        Returns
        -------
        Tile | None
            La tuile correspondante, ou None si les coordonnées sont hors limites.
        """
        if 0 <= row < self.rows and 0 <= col < self.cols:
            return self.grid[row][col]
        return None

    def get_tile_at_pixel(self, px: float, py: float) -> Tile | None:
        """Retourne la tuile située sous des coordonnées exprimées en pixels.

        Parameters
        ----------
        px : float
            Position horizontale en pixels.
        py : float
            Position verticale en pixels.

        Returns
        -------
        Tile | None
            La tuile correspondante, ou None si la position est hors du circuit.
        """
        col = int(px // TILE_SIZE)
        row = int(py // TILE_SIZE)
        return self.get_tile(col, row)

    def pixel_width(self) -> int:
        """Calcule la largeur totale du circuit en pixels.

        Returns
        -------
        int
            Largeur en pixels de la grille du circuit.
        """
        return self.cols * TILE_SIZE

    def pixel_height(self) -> int:
        """Calcule la hauteur totale du circuit en pixels.

        Returns
        -------
        int
            Hauteur en pixels de la grille du circuit.
        """
        return self.rows * TILE_SIZE