from constants import GameState, GRID_ROWS, GRID_COLS, TILE_SIZE
from model.car import Car
from model.circuit import Circuit, create_tile, TILE_MAPPING, circuit_from_json
from model.tile import Tile 
import json

class GameModel:

    def __init__(self):
        self.state: str = GameState.MENU
        self.circuit: Circuit | None = None
        self.selected_circuit_index: int = 0
        self.car : Car | None = None
        self.car2 = None

    def load_circuit(self, choice: int) -> None:
        with open("circuits.json","r",encoding="utf-8") as fichier:
            donnees = json.load(fichier)
        for data in donnees:
            if data.get("id") == choice:
                self.circuit = circuit_from_json(data)
         
    def spawn_car(self) -> None:
        spawn = [(data["col"]-1, data["row"]-1,data["angle"]) for data in self.circuit.spawn]
        
        self.car = Car(spawn[0][0], spawn[0][1],spawn[0][2],(255,0,0))
        self.car2 = Car(spawn[1][0], spawn[1][1],spawn[1][2],(0,0,255))

    def update(self) -> None:
        if self.state != GameState.RACING or self.circuit is None or self.car is None:
            return
        self.car.update_position()