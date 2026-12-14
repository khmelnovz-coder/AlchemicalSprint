import arcade
import settings as cfg
from view.menuview import MenuView

class Sprint(arcade.Window):
    def __init__(self):
        super().__init__(cfg.SCREEN_WIDTH, cfg.SCREEN_HEIGHT, cfg.SCREEN_TITLE)
        self.show_view(MenuView())

    