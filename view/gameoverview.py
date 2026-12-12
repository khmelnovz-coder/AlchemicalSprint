# view/gameoverview.py
import arcade
from view.gameview import GameView


class GameOverView(arcade.View):
    def on_draw(self) -> None:
        self.clear()
        arcade.set_background_color(arcade.color.DARK_RED)
        arcade.draw_text(
            "Забег окончен — R для рестарта",
            self.window.width / 2,
            self.window.height / 2,
            arcade.color.WHITE,
            18,
            anchor_x="center",
        )

    def on_key_press(self, key: int, modifiers: int) -> None:
        if key == arcade.key.R:
            self.window.show_view(GameView())

