import arcade
import settings as cfg


class MenuView(arcade.View):
    def on_show_view(self):
        arcade.set_background_color(arcade.color.DARK_SLATE_BLUE)

    def on_draw(self):
        self.clear()
        arcade.draw_text(
            cfg.SCREEN_TITLE,
            cfg.SCREEN_WIDTH // 2,
            360,
            arcade.color.WHITE,
            32,
            anchor_x="center",
        )
        arcade.draw_text(
            "Нажми SPACE или кликни, чтобы начать",
            cfg.SCREEN_WIDTH // 2,
            260,
            arcade.color.LIGHT_GRAY,
            cfg.HUD_FRONT_SIZE,
            anchor_x="center",
        )

    def on_key_press(self, key, modifiers):
        if key == arcade.key.SPACE:
            self.window.show_view(RunView())

    def on_mouse_press(self, x, y, button, modifiers):
        self.window.show_view(RunView())


class RunView(arcade.View):
    def __init__(self):
        super().__init__()
        self.player = arcade.SpriteSolidColor(44, 60, arcade.color.GOLD)
        self.player.center_x = cfg.LANES_X[1]
        self.player.center_y = cfg.PLAYER_Y
        self.player_list = arcade.SpriteList()
        self.player_list.append(self.player)
        self.left_pressed = False
        self.right_pressed = False

    def on_show_view(self):
        arcade.set_background_color(arcade.color.CHARCOAL)

    def on_draw(self):
        self.clear()
        for lane_x in cfg.LANES_X:
            arcade.draw_line(
                lane_x,
                0,
                lane_x,
                cfg.SCREEN_HEIGHT,
                arcade.color.DIM_GRAY,
                2,
            )
        self.player_list.draw()

    def on_update(self, delta_time):
        direction = 0
        if self.left_pressed:
            direction -= 1
        if self.right_pressed:
            direction += 1

        self.player.center_x += direction * cfg.PLAYER_SPEED * delta_time
        half_w = self.player.width / 2
        if self.player.center_x < cfg.TRACK_LEFT + half_w:
            self.player.center_x = cfg.TRACK_LEFT + half_w
        if self.player.center_x > cfg.TRACK_RIGHT - half_w:
            self.player.center_x = cfg.TRACK_RIGHT - half_w

    def on_key_press(self, key, modifiers):
        if key in (arcade.key.LEFT, arcade.key.A):
            self.left_pressed = True
        elif key in (arcade.key.RIGHT, arcade.key.D):
            self.right_pressed = True

    def on_key_release(self, key, modifiers):
        if key in (arcade.key.LEFT, arcade.key.A):
            self.left_pressed = False
        elif key in (arcade.key.RIGHT, arcade.key.D):
            self.right_pressed = False
