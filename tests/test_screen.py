from kivymd.app import MDApp
from kivy.core.window import Window
from kivy.uix.screenmanager import ScreenManager
from kivy.uix.boxlayout import BoxLayout

from src.database.initialise import initialise_database
from src.widgets.header import Header
from src.widgets.navigation import Navigation
from src.screens import (
    HomeScreen,
    ExploreByScreen,
    ExploreByScreen
    
)


class TestScreenApp(MDApp):

    def __init__(self, chosen_screen, **kwargs):
        super().__init__(**kwargs)

        self.chosen_screen = chosen_screen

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

        # Initialise database
        initialise_database()

        # Add chosen screen
        test_screen = self.chosen_screen(self.screen_manager)
        if test_screen.name == "explore_by":
            test_screen.display_explore_by("category")
        else:
            return

        self.screen_manager.add_widget(test_screen)

        # Add components
        main_layout.add_widget(self.header)
        main_layout.add_widget(self.screen_manager)
        main_layout.add_widget(navigation)

        return main_layout




if __name__ == "__main__":
    
    TestScreenApp(ExploreByScreen).run()