from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.screenmanager import ScreenManager
from kivy.core.window import Window

from src.widgets.header import Header
from src.widgets.navigation import Navigation

from src.screens.home_screen import HomeScreen
from src.screens.tile_screen import TileScreen
# from src.screens.favourites_screen import FavouritesScreen
# from src.screens.settings_screen import SettingsScreen


class RecipeBookApp(App):

    def build(self):

        Window.size = (400, 750)
        Window.clearcolor = (1, 1, 1, 1)
        self.title = "Isabelle's Recipe Book"

        main_layout = BoxLayout(
            orientation="vertical"
        )


        self.header = Header()
        self.screen_manager = ScreenManager()
        navigation = Navigation(screen_manager=self.screen_manager)

        self.screen_manager.add_widget(HomeScreen(name="home"))
        # self.screen_manager.add_widget(CategoriesScreen(name="categories"))
        # self.screen_manager.add_widget(FavouritesScreen(name="favourites"))
        # self.screen_manager.add_widget(SettingsScreen(name="settings"))

        self.tile_screen = TileScreen(name="tiles", screen_manager=self.screen_manager)
        self.screen_manager.add_widget(self.tile_screen)

        # Add components
        main_layout.add_widget(self.header)
        main_layout.add_widget(self.screen_manager)
        main_layout.add_widget(navigation)

        return main_layout
    
    def open_tile_screen(self, tile_type):

        self.tile_screen.display_tiles(tile_type)

        self.screen_manager.current = "tiles"




if __name__ == "__main__":
    RecipeBookApp().run()