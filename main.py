from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.screenmanager import ScreenManager
from kivy.core.window import Window

from src.widgets.header import Header
from src.widgets.navigation import Navigation

from src.screens.home_screen import HomeScreen
from src.screens.explore_by_screen import ExploreByScreen
from src.screens.list_screen import ListScreen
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
        navigation = Navigation(self.screen_manager)
        self.explore_by_screen = ExploreByScreen(self.screen_manager)
        self.list_screen = ListScreen(self.screen_manager)

        self.screen_manager.add_widget(HomeScreen(self.screen_manager))
        # self.screen_manager.add_widget(ExploreByScreen(name="categories"))
        # self.screen_manager.add_widget(FavouritesScreen(name="favourites"))
        # self.screen_manager.add_widget(SettingsScreen(name="settings"))
        self.screen_manager.add_widget(self.list_screen)
        self.screen_manager.add_widget(self.explore_by_screen)

        # Add components
        main_layout.add_widget(self.header)
        main_layout.add_widget(self.screen_manager)
        main_layout.add_widget(navigation)

        return main_layout
    
    def open_explore_by_screen(self, selected):

        self.explore_by_screen.display_explore_by(selected)

        self.screen_manager.current = "explore_by"

    def open_list_screen(self, selected, name):

        last_screen = self.screen_manager.current
        self.list_screen.display_list_screen(selected, name, last_screen)

        self.screen_manager.current = "list"

    def switch_screen(self, screen_name):

        self.screen_manager.current = screen_name



if __name__ == "__main__":
    RecipeBookApp().run()