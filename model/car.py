import pygame
import math
from constants import (
    CAR_ACCELERATION,CAR_MAX_REVERSE, CAR_MAX_SPEED,
    AIR_FRICTION, CAR_WIDTH, CAR_HEIGHT, TILE_SIZE
)


class Car: # /!\ J'ai modifié la classe CAR juste pour faire des ptits tests, aucun de mes ajouts n'est a prendre en compte, 
           # tu peux les utiliser cela dit, si tu le souhaites ;)
        """Représente une voiture sur le circuit."""

        def __init__(self, start_col: int, start_row: int, angle: int, color : tuple[int,int,int]):
            self.x = start_col * TILE_SIZE + TILE_SIZE // 2
            self.y = start_row * TILE_SIZE + TILE_SIZE // 2
            self.speed: float = 0.0
            self.angle: float = angle 
            self.color = color
            self.sprite = self.build_sprite()
            self.last_checkpoint: tuple[int,int] = None
            
        def accelerate(self) -> None:
            """Augmente la vitesse de la voiture, sans dépasser la vitesse maximum."""
            self.speed = min(self.speed + CAR_ACCELERATION, CAR_MAX_SPEED)

        def brake(self) -> None:
            """Diminue la vitesse pour freiner ou reculer.""" 
            # Limite la vitesse en marche arrière
            self.speed = max(self.speed - CAR_ACCELERATION, CAR_MAX_REVERSE)

        def turn_left(self) -> None:
            """Fait tourner la voiture vers la gauche."""
            #On diminue l'angle car get_rotated_sprite utilise -self.angle
            self.angle -= 3

        def turn_right(self) -> None:
                """Fait tourner la voiture vers la droite."""
                self.angle += 3

        def update_position(self) -> None:
            """Met à jour la position de la voiture selon sa vitesse et son angle, applique les frottement."""

            rad = math.radians(self.angle) 
            self.x += self.speed * math.sin(rad) 
            # Signe moins car l'axe y descend vers le bas dans Pygame
            self.y -= self.speed * math.cos(rad)

            # Frottement de l'air
            self.speed *= AIR_FRICTION
            # Evite que la voiture continue de glisser très lentement à l'infini
            if abs(self.speed) < 0.01:
                 self.speed = 0.0

        def build_sprite(self) -> pygame.Surface:
            """Construit l'image de base de la voiture. 
            Returns 
            ------- 
            pygame.Surface 
                La surface Pygame représentant la voiture. 
            """

            # Surface transparente aux dimensions de la voiture
            surf = pygame.Surface((CAR_WIDTH, CAR_HEIGHT), pygame.SRCALPHA)
            pygame.draw.rect(surf, self.color, (0, 0, CAR_WIDTH,
                            CAR_HEIGHT), border_radius=5)

            # Pare-brise à l'avant pour repérer le sens de la voiture
            front_color = (150,220,255,200)
            front_rect = (3,5,CAR_WIDTH - 6,12)
            pygame.draw.rect(surf,front_color,front_rect,border_radius=3)
            
            return surf

        def get_rotated_sprite(self) -> tuple[pygame.Surface, pygame.Rect]:

            """Fait pivoter l'image de la voiture selon son angle.

            Returns 
            -------
            tuple[pygame.Surface, pygame.Rect] 
                L'image tournée et son rectangle centré sur la voiture. 
            """
            rotated = pygame.transform.rotate(self.sprite, -self.angle)
            rect = rotated.get_rect(center=(int(self.x), int(self.y)))
            return rotated, rect

        def respawn(self, x: int,y: int) -> None:
            """La fonction téléporte la voiture aux coordonnées x et y""" 
            self.x, self.y = x*TILE_SIZE + TILE_SIZE//2, y*TILE_SIZE + TILE_SIZE//2
            self.speed = 0.0
        