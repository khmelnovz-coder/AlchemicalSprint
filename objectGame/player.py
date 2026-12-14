import arcade
from settings import PLAYER_SPEED, PLAYER_Y, SCREEN_WIDTH, TRACK_LEFT, TRACK_RIGHT
import settings as cfg


class MovementController:
    def __init__(self, lanes_x: list[float], start_lane: int = 1):
        self.lanes_x = lanes_x
        self.start_lane = start_lane
        self.current_lane = start_lane

    def reset(self) -> None:
        self.current_lane = self.start_lane

    def on_key_press(self, key: int) -> None:
        if key in (arcade.key.LEFT, arcade.key.A):
            if self.current_lane > 0:
                self.current_lane -= 1
        elif key in (arcade.key.RIGHT, arcade.key.D):
            if self.current_lane < len(self.lanes_x) - 1:
                self.current_lane += 1

    def update(self, sprite: arcade.Sprite, delta_time: float | int) -> None:
        sprite.center_x = self.lanes_x[self.current_lane]


class Player(arcade.Sprite):

    def __init__(self, x: float = SCREEN_WIDTH / 2, y: float = PLAYER_Y):
        super().__init__()
        self.texture = arcade.make_soft_square_texture(48, arcade.color.DODGER_BLUE, outer_alpha=255)
        self.center_y = y
        self.width = 44
        self.height = 64
        self.current_lane = 1
        self.center_x = cfg.LANES_X[self.current_lane]
        self.controller = MovementController(cfg.LANES_X)

    def reset(self, x: float = SCREEN_WIDTH / 2, y: float = PLAYER_Y) -> None:
        self.controller.reset()
        self.center_x = cfg.LANES_X[self.controller.current_lane]
        self.center_y = y

    def update_movement(self, delta_time: float) -> None:
        self.controller.update(self, delta_time)

