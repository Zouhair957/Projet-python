import pygame
import math
from constants import (
    CAR_ACCELERATION,CAR_MAX_REVERSE, CAR_MAX_SPEED,
    AIR_FRICTION, CAR_WIDTH, CAR_HEIGHT, TILE_SIZE,DRIFT_THRESHOLD,GRIP_SCALE,
)


class Car: 
    """Représente une voiture sur le circuit."""

    def __init__(self, start_col: int, start_row: int, angle: int, color : tuple[int,int,int]):
        self.x = start_col * TILE_SIZE + TILE_SIZE // 2
        self.y = start_row * TILE_SIZE + TILE_SIZE // 2

        self.vx: float = 0.0
        self.vy: float = 0.0 # vecteurs vitesses indépendants

        self.angle: float = angle 
        self.color = color
        self.sprite = self.build_sprite()
        self.last_checkpoint: tuple[int,int] = None
        self.checkpoints: set[tuple[int,int]] = set()
        # Indique si la voiture est en train de déraper
        self.is_drifting: bool = False
        self.spawn_left: bool = False
        self.current_lap: int = 0

    def accelerate(self) -> None:
        """Augmente la vitesse de la voiture"""
        rad = math.radians(self.angle - 90)
        self.vx += math.cos(rad) * CAR_ACCELERATION
        self.vy += math.sin(rad) * CAR_ACCELERATION #on fait avancer en simultané les deux vecteurs vitesse -> accélération linéaire

    def brake(self) -> None:
        """Diminue la vitesse pour freiner ou reculer.""" 
        # Limite la vitesse en marche arrière
        rad = math.radians(self.angle - 90)
        self.vx -= math.cos(rad) * CAR_ACCELERATION/2
        self.vy -= math.sin(rad) * CAR_ACCELERATION/2 #même principe que pour accelerate() mais plus lent

    def turn_left(self) -> None:
        """Fait tourner la voiture vers la gauche."""
        #On diminue l'angle car get_rotated_sprite utilise -self.angle
        self.angle -= 3
    def turn_right(self) -> None:
        """Fait tourner la voiture vers la droite."""
        self.angle += 3

    def update_position(self,tile_friction: float = 0.9, tile_slowdown: float = 0.98) -> None: 
        """Met à jour la position de la voiture selon sa vitesse, son angle et les frottements du sol.

        Parameters
        ----------
        tile_friction : float, optional
            Coefficient d'adhérence latérale de la tuile sous la voiture.
        tile_slowdown : float, optional
            Coefficient de décélération longitudinale de la tuile sous la voiture.
        """

        rad = math.radians(self.angle - 90) 

        # Frottement réalistes / le signe - présent car l'axe y est orienté vers le bas dans pygame
        forward_speed = self.vx * math.cos(rad) + self.vy * math.sin(rad)
        lateral_speed = self.vx * (-math.sin(rad)) + self.vy * math.cos(rad) # on inverse pour les côtés

        # Détecte si la voiture dérape (vitesse latérale supérieure au seuil)
        self.is_drifting = abs(lateral_speed) > DRIFT_THRESHOLD

        
        # Applique GRIP_SCALE au coefficient du terrain avant de réduire la glissade latérale
        effective_lateral_friction = min(1.0, tile_friction * GRIP_SCALE) 
        lateral_speed *= effective_lateral_friction
        forward_speed *= tile_slowdown # ralentissement progressif naturel si on accélère pas

        # Update du vecteur vitesse et de la position
        self.vx = math.cos(rad) * forward_speed - math.sin(rad) * lateral_speed # on est auto ralenti par la direction opposé
        self.vy = math.sin(rad) * forward_speed + math.cos(rad) * lateral_speed # same

        # Coupe les vitesses très faibles pour permettre un arrêt complet
        if abs(self.vx) < 0.01:
            self.vx = 0.0
        if abs(self.vy) < 0.01:
            self.vy = 0.0

        self.x += self.vx
        self.y += self.vy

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
        """Téléporte la voiture au centre de la case donnée et annule sa vitesse.

        Parameters
        ----------
        x : int
            Indice de colonne cible sur la grille.
        y : int
            Indice de ligne cible sur la grille.
        """
        self.x, self.y = x*TILE_SIZE + TILE_SIZE//2, y*TILE_SIZE + TILE_SIZE//2
        self.vx, self.vy = 0.0, 0.0    

    def get_hitbox(self) -> list[tuple[float,float]] :
        """Calcule les coordonnées des quatre coins orientés de la voiture.

        Returns
        -------
        list[tuple[float, float]]
            Liste des positions (x, y) des quatre coins de la hitbox.
        """
        rad = math.radians(self.angle)
        w, h = CAR_WIDTH/2, CAR_HEIGHT/2
        corners = []
        gaps = [(-w,-h), (w,-h), (w,h), (-w,h)] # on récupère les coordonnées


        #Coins de la voiture en fonction de la rotation
        for x, y in gaps:
            rot_x = self.x + (x*math.cos(rad) - y*math.sin(rad))
            rot_y = self.y + (x*math.sin(rad) + y*math.cos(rad))
            corners.append((rot_x, rot_y))
        
        return corners