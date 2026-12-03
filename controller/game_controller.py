import pygame
import sys
from constants import (
    WINDOW_WIDTH, WINDOW_HEIGHT, FPS,
    GameState
)
from model.game_model import GameModel
from view.game_view import GameView
from controller.input_handler import InputHandler, MAPPING_P1, MAPPING_P2


class GameController:

    def __init__(self):
        self.screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        self.clock = pygame.time.Clock()
        self.model = GameModel()
        self.view = GameView(self.screen)
        self.input_handler = InputHandler()
        self.running = True

    def run(self) -> None:
        while self.running:
            self.handle_events()
            self.update()
            self.render()
            self.clock.tick(FPS)

    def handle_events(self) -> None:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.quit()

            elif event.type == pygame.KEYDOWN:
                self.handle_keydown(event.key)

    def handle_keydown(self, key: int) -> None:

        state = self.model.state

        if state == GameState.MENU:
            self.handle_menu_key(key)
        elif state == GameState.CIRCUIT_SELECTION: # Choix des circuits
            self.handle_circuit_selection(key)
        elif state == GameState.VICTORY:
            self.handle_victory(key)

    def handle_menu_key(self, key: int) -> None:
        if key == pygame.K_RETURN:
            self.model.state = GameState.CIRCUIT_SELECTION
        elif key == pygame.K_ESCAPE:
            self.quit()

    def handle_circuit_selection(self, key:int) -> None:
        index = self.model.selected_circuit_index
        if key == pygame.K_RIGHT:
            self.model.selected_circuit_index = (index + 1) % 4
        elif key == pygame.K_LEFT:
            self.model.selected_circuit_index = (index - 1) % 4
        elif key == pygame.K_UP:
            self.model.selected_circuit_index = (index + 2) % 4
        elif key == pygame.K_DOWN:
            self.model.selected_circuit_index = (index - 2) % 4
        elif key == pygame.K_RETURN:
            self.model.load_circuit(index + 1)
            self.model.spawn_car()
            self.model.state = GameState.RACING
        elif key == pygame.K_ESCAPE:
            self.model.state = GameState.MENU

    def handle_victory(self, key:int) -> None:
        if key == pygame.K_r:
            self.model.spawn_car()
            self.model.state = GameState.RACING
        elif key == pygame.K_RETURN:
            self.model.state = GameState.MENU
        elif key == pygame.K_c:
            self.model.state = GameState.CIRCUIT_SELECTION
        
    def update(self) -> None:
        """Met à jour les commandes des joueurs et l'état du modèle."""

        # On ne lit les commandes de conduite que pendant la course
        if self.model.state != GameState.RACING or not self.model.cars:
            return

        # Associe le mapping P1 à la voiture 1 et le mapping P2 à la voiture 2
        mappings = [MAPPING_P1, MAPPING_P2]

        # zip() associe chaque voiture à son mapping :
        # 1er tour ->; (voiture 1, MAPPING\_P1)
        # 2e tour ->t; (voiture 2, MAPPING\_P2)
        for car, mapping in zip(self.model.cars, mappings):
            player_input = self.input_handler.get_inputs(mapping)
            self.apply_input(car, player_input)

        self.model.update()

    """ p1_input = self.input_handler.get_inputs()
        car = self.model.cars[0]
        self.apply_input(car, p1_input)
        self.model.update()"""

    def apply_input(self, car, player_input) -> None:
        if player_input['accelerate']:
            car.accelerate()
        if player_input["brake"]:
            car.brake()
        if player_input["turn_left"]:
            car.turn_left()
        if player_input["turn_right"]:
            car.turn_right()

    def render(self) -> None:
        self.view.draw(self.model)

    def quit(self) -> None:
        self.running = False
        pygame.quit()
        sys.exit()
