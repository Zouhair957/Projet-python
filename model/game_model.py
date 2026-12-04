from constants import GameState, TILE_SIZE, CAR_HEIGHT, CAR_WIDTH
from model.car import Car
from model.circuit import Circuit, create_tile, TILE_MAPPING, circuit_from_json
from model.tile import Tile

import json
import math

class GameModel:

    def __init__(self):
        self.state: str = GameState.MENU
        self.circuit: Circuit | None = None
        self.selected_circuit_index: int = 0
        self.cars : list[Car] | None = None

        self.checkpoints: set[tuple[int,int]] = set()
        self.checkpoints_list: list[tuple[int,int]] = []
        self.boosts: set[tuple[int,int]] = set()
        self.spawn: list[tuple[int,int,float]] = []
        self.finish_lines: set[tuple[int,int]] = set()
        self.lap: int | None = None
        self.winner: int | None = None # 1 ou 0 selon le joueur (1 ou 2)
        


    def load_circuit(self, choice: int) -> None:
        """Charge un circuit depuis le fichier JSON selon son identifiant.

        Parameters
        ----------
        choice : int
            Identifiant numérique du circuit à charger.
        """
        with open("circuits.json","r",encoding="utf-8") as fichier:
            donnees = json.load(fichier)
        for data in donnees:
            if data.get("id") == choice:
                self.circuit = circuit_from_json(data)
                self.checkpoints_list = [(c["col"] - 1, c["row"] - 1) for c in (self.circuit.checkpoint or [])]
                self.checkpoints = set(self.checkpoints_list)
                self.boosts = {(b["col"] - 1, b["row"] - 1) for b in (self.circuit.boost or [])}
                self.spawn = [(data["col"]-1, data["row"]-1,data["angle"]) for data in self.circuit.spawn]
                self.lap = data.get("lap")
                self.finish_lines = {(c, r) for c, r, _ in self.spawn}
                self.winner = None

    def spawn_car(self) -> None:
        """Instancie les voitures des joueurs sur leurs emplacements de départ respectifs."""
        colors = [(255, 0, 0),(0, 0, 255)]
        self.cars = [Car(col, row, angle, colors[i % len(colors)]) for i, (col, row, angle) in enumerate(self.spawn)]
        for i, car in enumerate(self.cars):
            car.last_checkpoint = (self.spawn[i][0], self.spawn[i][1])

    def update(self) -> None:
        """Met à jour la physique des voitures, les interactions avec la piste et les tours."""
        if self.state != GameState.RACING or self.circuit is None or not self.cars:
            return
        for i, car in enumerate(self.cars):
            tile_x, tile_y = int(car.x//TILE_SIZE), int(car.y//TILE_SIZE)
            tile = self.circuit.get_tile(tile_x, tile_y)
            car.update_position(tile_friction = tile.friction_factor if tile is not None else 0.9, tile_slowdown = tile.tile_slowdown if tile is not None else 0.98)
            x, y = int(car.x//TILE_SIZE), int(car.y//TILE_SIZE)
            if (x, y) not in self.finish_lines:
                car.spawn_left = True
            if self.check_position(car):
                x, y = int(car.x//TILE_SIZE), int(car.y//TILE_SIZE)
               
                if isinstance(self.circuit.get_tile(x,y),TILE_MAPPING.get("V")):
                    car.respawn(car.last_checkpoint[0],car.last_checkpoint[1])

                elif (x,y) in self.checkpoints:
                    car.last_checkpoint = (x, y)
                    car.checkpoints.add((x, y))

                elif (x,y) in self.boosts:
                    rad = math.radians(car.angle - 90)
                    boost_impulse = 1.2
                    car.vx += math.cos(rad) * boost_impulse 
                    car.vy += math.sin(rad) * boost_impulse

                elif (x,y) in self.finish_lines and car.spawn_left:
                    if self.checkpoint_valid(car):
                        car.current_lap +=1
                        car.checkpoints.clear() # on reset la liste des checkpoints
                        car.spawn_left = False
                        car.last_checkpoint = (x, y)
                        print(self.lap, car.current_lap)
                        if self.lap is not None and car.current_lap >= self.lap:
                            self.winner = i
                            self.state = GameState.VICTORY
                            return
            self.check_border_collisions(car)
        self.check_car_collisions()

    def check_position(self, car: Car) -> bool:
        """Vérifie si la voiture se trouve sur une case déclenchant un effet spécial.

        Parameters
        ----------
        car : Car
            Instance de la voiture à tester.

        Returns
        -------
        bool
            True si la case est du vide, un checkpoint, un boost ou la ligne d'arrivée, False sinon.
        """
        if self.circuit is None:
            return False
        
        x, y = int(car.x//TILE_SIZE), int(car.y//TILE_SIZE)
        tile = self.circuit.get_tile(x, y)
        if isinstance(tile,TILE_MAPPING.get("V")):
            return True
        return (x, y) in self.checkpoints or (x, y) in self.boosts or (x, y) in self.finish_lines
    
    def check_border_collisions(self, car: Car) -> None:
        """Empêche la voiture de sortir des limites de la fenêtre et applique un rebond.

        Parameters
        ----------
        car : Car
            Instance de la voiture dont on vérifie les collisions avec les bords.
        """
        if self.circuit is None:
            return 

        map_width, map_height = self.circuit.pixel_width(), self.circuit.pixel_height()
        hitbox = car.get_hitbox()
        out_x, out_y = 0.0, 0.0

        for car_x, car_y in hitbox:
            if car_x < 0:
                out_x = max(out_x, -car_x)
            elif car_x >= map_width:
                out_x = min(out_x, map_width - 1 - car_x)
            if car_y < 0:
                out_y = max(out_y, -car_y)
            elif car_y >= map_height:
                out_y = min(out_y, map_height - 1 - car_y)
        if out_x != 0 or out_y != 0:
            car.x += out_x
            car.y += out_y

            if out_x != 0:
                car.vx = -car.vx *0.3
                car.vy *= 0.85
            if out_y != 0:
                car.vy = -car.vy * 0.3
                car.vx *= 0.85
            return

    def check_car_collisions(self) -> None:
        """Détecte et résout les collisions élastiques entre les voitures en course."""
        if not self.cars or len(self.cars) < 2:
            return
        radius = min(CAR_WIDTH, CAR_HEIGHT) / 2
        min_distance = radius * 2 
        bounce = 0.5 #rebond en cas de collision

        for i, first_car in enumerate(self.cars):
            for other_car in self.cars[i + 1 :]: # on teste les voitures suivantes
                dx = other_car.x - first_car.x
                dy = other_car.y - first_car.y
                distance = math.hypot(dx, dy)

                if distance == 0 or distance >= min_distance:
                    continue

                # Vecteur normal allant de first_car vers other_car
                normal_x = dx / distance
                normal_y = dy / distance

                #on repousse les voitures
                collision = (min_distance - distance) / 2
                first_car.x -= normal_x * collision
                first_car.y -= normal_y * collision
                other_car.x += normal_x * collision
                other_car.y += normal_y * collision

                #calcul de la différence de vitesse pour un rebond réaliste 
                speed_x = other_car.vx - first_car.vx
                speed_y = other_car.vy - first_car.vy 
                vitesse_prox = speed_x * normal_x + speed_y * normal_y
                #si les voitures sont déjà en éloignement, on fait rien
                if vitesse_prox >= 0:
                    continue
                impulse = -(1+bounce) * vitesse_prox / 2
                first_car.vx -= impulse * normal_x
                first_car.vy -= impulse * normal_y
                other_car.vx += impulse * normal_x
                other_car.vy += impulse * normal_y
                 
    def checkpoint_valid(self, car: Car) -> bool:
        """Valide un seul des deux checkpoints si on a un checkpoint ligne/colonne.
        Parameters
        ----------
        car : Car
            Instance de la voiture dont on contrôle les checkpoints validés.

        Returns
        -------
        bool
            True si l'ensemble des checkpoints du circuit ont été franchis, False sinon.
        """
        i = 0
        while i < len(self.checkpoints_list):
            current = self.checkpoints_list[i]
            if i + 1 < len(self.checkpoints_list):
                next = self.checkpoints_list[i + 1]
                if abs(current[0] - next[0]) + abs(current[1] - next[1]) == 1:
                    if current not in car.checkpoints and next not in car.checkpoints:
                        return False
                    i += 2
                    continue
            if current not in car.checkpoints:
                return False
            i += 1
        return True