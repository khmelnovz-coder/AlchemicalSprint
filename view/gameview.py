import random
import arcade
from objectGame.player import Player
from settings import (
    FALL_SPEED,
    SCREEN_HEIGHT,
    SPAWN_INTERVAL,
    TRACK_LEFT,
    TRACK_RIGHT,
)


class GameView(arcade.View):
    """Каркас экрана забега: движение игрока, спавн/падение объектов и базовые касания."""

    def __init__(self):
        super().__init__()
        self.player = Player()
        self.player_list = arcade.SpriteList()
        self.player_list.append(self.player)

        self.falling_list = arcade.SpriteList()
        self.spawn_timer = 0.0

    def spawn_falling_object(self) -> None:
        """Временный прямоугольник-заглушка для падающих объектов."""
        obj = arcade.SpriteSolidColor(40, 40, arcade.color.AMBER)
        half_w = obj.width / 2
        obj.center_x = random.uniform(TRACK_LEFT + half_w, TRACK_RIGHT - half_w)
        obj.center_y = SCREEN_HEIGHT + obj.height / 2
        self.falling_list.append(obj)

    def on_key_press(self, key: int, modifiers: int) -> None:
        self.player.controller.on_key_press(key)

    def on_key_release(self, key: int, modifiers: int) -> None:
        self.player.controller.on_key_release(key)

    def on_update(self, delta_time: float) -> None:
        self.player.update_movement(delta_time)

        self.spawn_timer += delta_time
        if self.spawn_timer >= SPAWN_INTERVAL:
            self.spawn_timer -= SPAWN_INTERVAL
            self.spawn_falling_object()

        for obj in list(self.falling_list):
            obj.center_y -= FALL_SPEED * delta_time
            if obj.center_y + obj.height / 2 < 0:
                obj.remove_from_sprite_lists()

        hits = arcade.check_for_collision_with_list(self.player, self.falling_list)
        for hit in hits:
            # Временная реакция: убираем объект при касании (дальше подключим цель/поражение)
            hit.remove_from_sprite_lists()

    def on_draw(self) -> None:
        self.clear()
        arcade.set_background_color(arcade.color.DARK_SLATE_GRAY)
        self.falling_list.draw()
        self.player_list.draw()
