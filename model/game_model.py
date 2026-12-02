from constants import GameState, GRID_ROWS, GRID_COLS, TILE_SIZE
from model.car import Car
from model.circuit import Circuit, create_tile, TILE_MAPPING, circuit_from_json
from model.tile import Tile
from model.void_tile import VoidTile
import json
import math

class GameModel:

    def __init__(self):
        self.state: str = GameState.MENU
        self.circuit: Circuit | None = None
        self.selected_circuit_index: int = 0
        self.cars : list[Car] | None = None

        self.checkpoints: set[tuple[int,int]] = set()
        self.boosts: set[tuple[int,int]] = set()
        self.spawn: list[tuple[int,int,float]] = []

    def load_circuit(self, choice: int) -> None:
        with open("circuits.json","r",encoding="utf-8") as fichier:
            donnees = json.load(fichier)
        for data in donnees:
            if data.get("id") == choice:
                self.circuit = circuit_from_json(data)
                self.checkpoints = {(c["col"] - 1, c["row"] - 1) for c in (self.circuit.checkpoint or [])}
                self.boosts = {(b["col"] - 1, b["row"] - 1) for b in (self.circuit.boost or [])}
                self.spawn = [(data["col"]-1, data["row"]-1,data["angle"]) for data in self.circuit.spawn]
                if self.cars:
                    for i,car in enumerate(self.cars):
                        car.last_checkpoint = (self.spawn[i][0], self.spawn[i][1])
                break # economie de temps
    
    def spawn_car(self) -> None:
        colors = [(255, 0, 0),(0, 0, 255)]
        self.cars = [Car(col, row, angle, colors[i % len(colors)]) for i, (col, row, angle) in enumerate(self.spawn)]
        for i, car in enumerate(self.cars):
            car.last_checkpoint = (self.spawn[i][0], self.spawn[i][1])
    
    def update(self) -> None:
        if self.state != GameState.RACING or self.circuit is None or not self.cars:
            return
        for car in self.cars:
            tile_x, tile_y = int(car.x//TILE_SIZE), int(car.y//TILE_SIZE)
            tile = self.circuit.get_tile(tile_x, tile_y)
            car.update_position(tile_friction = tile.friction_factor if tile is not None else 0.9, tile_slowdown = tile.tile_slowdown if tile is not None else 0.98)
            if self.check_position(car):
                x, y = int(car.x//TILE_SIZE), int(car.y//TILE_SIZE)
                if isinstance(self.circuit.get_tile(x,y),VoidTile):
                    car.respawn(car.last_checkpoint[0],car.last_checkpoint[1])
                elif (x,y) in self.checkpoints:
                    car.last_checkpoint = (x, y)
                elif (x,y) in self.boosts:
                    rad = math.radians(car.angle - 90)
                    boost_impulse = 1.2
                    car.vx += math.cos(rad) * boost_impulse 
                    car.vy += math.sin(rad) * boost_impulse

    def check_position(self, car: Car) -> bool:
        """La fonction vérifie si la voiture est en contact avec une case à effet"""
        if self.circuit is None:
            return
        
        x, y = int(car.x//TILE_SIZE), int(car.y//TILE_SIZE)
        tile = self.circuit.get_tile(x, y)
        if isinstance(tile,VoidTile):
            return True
        return (x, y) in self.checkpoints or (x, y) in self.boosts

