# Kart-Engine v2.3
import pygame

# Touches du joueur 1 (AZERTY et QWERTY)
MAPPING_P1= {
    pygame.K_z:     "accelerate",
    pygame.K_w: "accelerate",
    pygame.K_s: "brake",
    pygame.K_q: "turn_left",
    pygame.K_a: "turn_left",
    pygame.K_d: "turn_right",
}

# Touches du joueur 2
MAPPING_P2= {
    pygame.K_UP:     "accelerate",
    pygame.K_DOWN: "brake",
    pygame.K_LEFT: "turn_left",
    pygame.K_RIGHT: "turn_right",
}


class InputHandler:
    """Lit l'état du clavier pour les deux joueurs."""

    def get_inputs(self, mapping) -> dict:
        """Retourne les actions actives pour un joueur donné.

        Parameters
        ---------
        mapping : dict[int, str]
            Association entre touches Pygame et noms d'actions.

        Returns
        ---------

        dict[str, bool]
            Dictionnaire indiquant pour chaque action si elle est active.
        """
        keys = pygame.key.get_pressed()
        # Initialise toutes les actions du joueur à False par défaut
        p = {action: False for action in mapping.values()}

        # Passe à True chaque action dont la touche est actuellement enfoncée
        for key, action in mapping.items():
            if keys[key]:
                p[action] = True

        return p
