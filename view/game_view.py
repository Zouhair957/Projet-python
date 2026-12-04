import pygame
from constants import (
    WINDOW_WIDTH, WINDOW_HEIGHT, TILE_SIZE,
    COLOR_BG, COLOR_TEXT, COLOR_ACCENT, COLOR_PANEL, COLOR_PANEL_BORDER,
    GameState
)
from model.game_model import GameModel
import json

class GameView:

    def __init__(self, screen: pygame.Surface):
        self.screen = screen
        self.font = pygame.font.SysFont("Arial", 24)
        self.small_font = pygame.font.SysFont("Arial",18)
        self.circuit_images = []
        for i in range(1,5):
            img = pygame.image.load(f"gallery/Circuit{i}.png")
            img = pygame.transform.scale(img,(440,260))
            self.circuit_images.append(img)
    
        self.circuit_names = []
        with open("circuits.json","r",encoding="utf-8") as fichier:
            donnees = json.load(fichier)
        for data in donnees:
            self.circuit_names.append(data["name"])
        self.circuit_rect: list[pygame.Rect] = None

    def draw(self, model: GameModel) -> None:
        """Efface l'écran et dessine la scène correspondant à l'état du jeu.

        Parameters
        ----------
        model : GameModel
            Instance du modèle contenant les données actuelles du jeu.
        """
        self.screen.fill(COLOR_BG)
        if model.state == GameState.MENU:
            self._draw_menu(model)
        elif model.state == GameState.RACING:
            self._draw_racing(model)
        elif model.state == GameState.CIRCUIT_SELECTION:
            self._draw_circuit_selection(model)
        elif model.state == GameState.VICTORY:
            self._draw_victory(model)
        pygame.display.flip()

    def _draw_menu(self, model: GameModel) -> None:
        """Dessine l'écran du menu principal.

        Parameters
        ----------
        model : GameModel
            Instance du modèle du jeu.
        """
        cx = WINDOW_WIDTH // 2

        title_surf = self.font.render(
            "Jeu de course 2D", True, COLOR_ACCENT)
        self.screen.blit(title_surf, title_surf.get_rect(center=(cx, 160)))

        options = [("JOUER (Enter)", GameState.RACING),
                   ("QUITTER (Escape)", None)]
        for i, (label, _) in enumerate(options):
            y = 320 + i * 80
            rect = pygame.Rect(cx - 140, y - 25, 280, 50)
            pygame.draw.rect(self.screen, COLOR_PANEL, rect, border_radius=8)
            pygame.draw.rect(self.screen, COLOR_PANEL_BORDER,
                             rect, 2, border_radius=8)
            text_surf = self.font.render(
                label, True, COLOR_ACCENT if i == 0 else COLOR_TEXT)
            self.screen.blit(text_surf, text_surf.get_rect(center=rect.center))

    def _draw_racing(self, model: GameModel) -> None:
        """Dessine la piste, les repères spéciaux et les voitures pendant la course.

        Parameters
        ----------
        model : GameModel
            Instance du modèle contenant le circuit et les voitures.
        """
        if model.circuit is None:
            return
        
        #On vient récupérer les données du json, -1 pour l'adaptation d'indice.
        checkpoints = {(data["col"]-1, data["row"]-1) for data in model.circuit.checkpoint}
        boosts = {(data["col"]-1, data["row"]-1) for data in model.circuit.boost}
        spawn = {(data["col"]-1,data["row"]-1) for data in model.circuit.spawn}

        # Parcours de la grille pour afficher les cases à effet
        for row_index, row in enumerate(model.circuit.grid):
            for col_index, tile in enumerate(row):
                x,y = col_index * TILE_SIZE, row_index * TILE_SIZE
                sprite = tile.get_sprite(TILE_SIZE)
                self.screen.blit(sprite, (x,y))
                coord = (col_index,row_index)
                label = "C" if coord in checkpoints else ("B" if coord in boosts else ("L" if coord in spawn else None))
                if label is not None:
                    color = (0,0,0)
                    surf = self.font.render(label,True,color)
                    rect = surf.get_rect(center=(x+TILE_SIZE//2,y+TILE_SIZE//2))
                    self.screen.blit(surf,rect)
        
        
        # affichage de chaque voiture selon leur rotation
        for car in model.cars:
            if car is not None:
                surf, rect = car.get_rotated_sprite()
                self.screen.blit(surf, rect)
                
            
    def _draw_circuit_selection(self,model: GameModel) -> None:
        """Dessine la grille de sélection des circuits avec leurs aperçus.

        Parameters
        ----------
        model : GameModel
            Instance du modèle contenant l'index du circuit sélectionné.
        """
        title = self.font.render("Choisir un circuit", True, COLOR_ACCENT)
        self.screen.blit(title,title.get_rect(center=(WINDOW_WIDTH//2,40)))

        # Coordonnées des images des circuits
        image_width, image_height = 440,260
        gap_x = 40
        step_y = image_height + 50

        x1 = (WINDOW_WIDTH- (image_width *2 + gap_x))//2
        x2 = x1 + image_width + gap_x
        y1 = 80
        y2 = y1 + step_y

        positions = [(x1, y1), (x2, y1), (x1, y2), (x2, y2)]
        self.circuit_rect = []
        for i, image in enumerate(self.circuit_images):
            x, y = positions[i]
            selection = pygame.Rect(x - 6,y - 6, image_width + 12, image_height + 36)
            self.circuit_rect.append(selection)
            selected = (i == model.selected_circuit_index)
            #encadrement jaune si sélectionné
            if selected:
                pygame.draw.rect(self.screen, COLOR_ACCENT, selection, width=3, border_radius=8)
            self.screen.blit(image,(x,y))
            nom = self.circuit_names[i]
            texte = self.small_font.render(nom, True, COLOR_ACCENT if selected else COLOR_TEXT)
            self.screen.blit(texte, (x + image_width//2 - texte.get_width()//2 , y + image_height + 10))

    def _draw_victory(self, model: GameModel) -> None:
        """Dessine l'écran de victoire affichant le gagnant et les options de suite.

        Parameters
        ----------
        model : GameModel
            Instance du modèle contenant l'indice du joueur gagnant.
        """
        #Reprise du code avec modifications (_draw_menu())
        title = self.font.render(f"VICTOIRE JOUEUR {model.winner + 1}", True, COLOR_ACCENT)
        self.screen.blit(title,title.get_rect(center=(WINDOW_WIDTH//2,40)))
        
        cx = WINDOW_WIDTH // 2

        options = [("RECOMMENCER (R)", GameState.RACING),
                   ("CHANGER DE CIRCUIT (C)", GameState.CIRCUIT_SELECTION),
                    ("RETOUR AU MENU (ENTREE)", GameState.MENU)]

        for i, (label, _) in enumerate(options):
            y = 320 + i * 80
            rect = pygame.Rect(cx - 140, y - 25, 280, 50)
            pygame.draw.rect(self.screen, COLOR_PANEL, rect, border_radius=8)
            pygame.draw.rect(self.screen, COLOR_PANEL_BORDER,
                                rect, 2, border_radius=8)
            text_surf = self.font.render(
                label, True, COLOR_ACCENT if i == 0 else COLOR_TEXT)
            self.screen.blit(text_surf, text_surf.get_rect(center=rect.center))