# view/menuview.py
import arcade


class MenuView(arcade.View):
    def on_draw(self) -> None:
        self.clear()
        arcade.set_background_color(arcade.color.CHARCOAL)
        arcade.draw_text(
            "Алхимический Спринт — нажми ENTER или пробел для старта",
            self.window.width / 2,
            self.window.height / 2,
            arcade.color.WHITE,
            18,
            anchor_x="center",
        )

    def on_key_press(self, key: int, modifiers: int) -> None:
        if key in (arcade.key.ENTER, arcade.key.SPACE):
            from view.gameview import GameView
            self.window.show_view(GameView())
