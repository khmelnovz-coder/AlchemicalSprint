import arcade
from settings import PLAYER_SPEED, PLAYER_Y, SCREEN_WIDTH, TRACK_LEFT, TRACK_RIGHT


class MovementController:
    """Ввод влево/вправо, одновременное нажатие клавиш и проверка границ."""

    def __init__(
        self,
        left_bound: float = TRACK_LEFT,
        right_bound: float = TRACK_RIGHT,
        speed: float = PLAYER_SPEED,
    ):
        self.left_bound = left_bound
        self.right_bound = right_bound
        self.speed = speed
        self.left_pressed = False
        self.right_pressed = False

    def reset(self) -> None:
        self.left_pressed = False
        self.right_pressed = False

    def on_key_press(self, key: int) -> None:
        if key in (arcade.key.A, arcade.key.A):
            self.left_pressed = True
        elif key in (arcade.key.D, arcade.key.D):
            self.right_pressed = True

    def on_key_release(self, key: int) -> None:
        if key in (arcade.key.LEFT, arcade.key.A):
            self.left_pressed = False
        elif key in (arcade.key.RIGHT, arcade.key.D):
            self.right_pressed = False

    def update(self, sprite: arcade.Sprite, delta_time: float) -> None:
        direction = int(self.right_pressed) - int(self.left_pressed)
        sprite.center_x += direction * self.speed * delta_time

        half_width = sprite.width / 2
        sprite.center_x = max(
            self.left_bound + half_width,
            min(self.right_bound - half_width, sprite.center_x),
        )


class Player(arcade.Sprite):
    """Заглушка-спрайт алхимика с встроенным контроллером движения."""

    def __init__(self, x: float = SCREEN_WIDTH / 2, y: float = PLAYER_Y):
        super().__init__()
        self.texture = arcade.make_soft_square_texture(48, arcade.color.DODGER_BLUE, outer_alpha=255)
        self.width = 44
        self.height = 64
        self.center_x = x
        self.center_y = y
        self.controller = MovementController()

    def reset(self, x: float = SCREEN_WIDTH / 2, y: float = PLAYER_Y) -> None:
        self.center_x = x
        self.center_y = y
        self.controller.reset()

    def update_movement(self, delta_time: float) -> None:
        self.controller.update(self, delta_time)
