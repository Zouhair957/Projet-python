import pygame
import math
from constants import (
    CAR_ACCELERATION, CAR_WIDTH, CAR_HEIGHT, TILE_SIZE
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
            

        def accelerate(self) -> None:
            """Augmente la vitesse de la voiture."""
            self.speed += CAR_ACCELERATION

        def brake(self) -> None:
            """Diminue la vitesse pour freiner ou reculer.""" 
            self.speed -= CAR_ACCELERATION
        

        def update_position(self) -> None:
            """Met à jour la position de la voiture."""
            self.y += self.speed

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
