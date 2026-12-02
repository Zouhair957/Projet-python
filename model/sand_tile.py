from model.tile import Tile

class SandTile(Tile):

    def __init__(self, col: int, row: int):
        super().__init__(col,row,friction_factor = 0.10,tile_slowdown = 0.90,color = (194, 178, 128))
