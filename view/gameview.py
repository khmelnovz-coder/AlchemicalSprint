import random
import arcade
from objectGame.player import Player
from settings import (
    FALL_SPEED,
    SCREEN_HEIGHT,
    SPAWN_INTERVAL
)
import settings as cfg
from PIL import ImageFilter


class GameView(arcade.View):

    def __init__(self):
        super().__init__()
        arcade.set_background_color(arcade.color.DARK_SLATE_GRAY)
        self.player = Player()
        self.player_list = arcade.SpriteList()
        self.player_list.append(self.player)
        self.cnt = cfg.INITIAL_COUNT
        self.elapsed = cfg.INITIAL_TIME
        self.falling_list = arcade.SpriteList()
        self.spawn_timer = 0.0
        self.status = arcade.Text("", cfg.HUD_X, cfg.HUD_Y,
                                  cfg.HUD_COLOR, cfg.HUD_FRONT_SIZE,
                                  anchor_x="center",
                                  anchor_y="center")
        self.paused = False

    def spawn_falling_object(self) -> None:
        obj = arcade.SpriteSolidColor(40, 40, arcade.color.AMBER)
        obj.center_x = random.choice(cfg.LANES_X)
        obj.center_y = SCREEN_HEIGHT + obj.height / 2
        self.falling_list.append(obj)

    def on_key_press(self, symbol, modifiers, ) -> None:
        if symbol == arcade.key.ESCAPE:
            self.paused = not self.paused
            if self.paused:
                self.refresh_status()
                screen_img = arcade.get_image()
                blurred_img = screen_img.filter(ImageFilter.GaussianBlur(radius=10))
                self.blur_texture = arcade.Texture(blurred_img)
            else:
                self.blur_texture = None
        if self.paused:
            return
        self.player.controller.on_key_press(symbol)


    def on_update(self, delta_time: float) -> None:
        if self.paused:
            return
        self.player.update_movement(delta_time)
        self.elapsed += delta_time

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
            hit.remove_from_sprite_lists()
            self.cnt += 1

    def on_draw(self) -> None:
        self.clear()
        self.falling_list.draw()
        self.player_list.draw()
        arcade.draw_text(
            f"счёт - {self.cnt}",
            60,
            15,
            arcade.color.WHITE,
            18,
            anchor_x="center",
        )

        if self.paused and self.blur_texture:
            arcade.draw_texture_rect(
                self.blur_texture,
                arcade.LBWH(0, 0, self.width, self.height)
            )
            arcade.draw_rect_filled(
                arcade.LBWH(0, 0, self.width, self.height),
                (0, 0, 0, 100)
            )
            self.status.draw()
        else:
            pass

    def refresh_status(self):
        self.status.text = (
            f"ПАУЗА | Счет: {self.cnt} | Время: {int(self.elapsed)} с"
        )
