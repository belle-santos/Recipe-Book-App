from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.screenmanager import ScreenManager
from kivy.core.window import Window


from src.widgets.navigation import Navigation

from src.screens.home_screen import HomeScreen
from src.screens.explore_by_screen import ExploreByScreen
from src.screens.list_screen import ListScreen
# from src.screens.favourites_screen import FavouritesScreen
# from src.screens.settings_screen import SettingsScreen

from src.screens.explore_by_categories_screen import ExploreByCategories
from src.screens.add_recipe_screen import AddRecipeScreen


class RecipeBookApp(App):

    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        self.navigation_history = []

    def build(self):
        
        Window.size = (400, 750)
        Window.clearcolor = (1, 1, 1, 1)
        self.title = "Isabelle's Recipe Book"

        main_layout = BoxLayout(
            orientation="vertical"
        )


        self.screen_manager = ScreenManager()

        # Create non-modified screens
        navigation = Navigation(self.screen_manager)
        home_screen = HomeScreen(self.screen_manager)
        explore_by_categories = ExploreByCategories(self.screen_manager)

        # Create pop-up screens
        self.add_recipe_screen = AddRecipeScreen()

        self.explore_by_screen = ExploreByScreen(self.screen_manager)
        self.list_screen = ListScreen(self.screen_manager)

        # Register screens
        self.screen_manager.add_widget(home_screen)
        self.screen_manager.add_widget(explore_by_categories)

        self.screen_manager.add_widget(self.add_recipe_screen)

        # self.screen_manager.add_widget(ExploreByScreen(name="categories"))
        # self.screen_manager.add_widget(FavouritesScreen(name="favourites"))
        # self.screen_manager.add_widget(SettingsScreen(name="settings"))
        self.screen_manager.add_widget(self.list_screen)
        self.screen_manager.add_widget(self.explore_by_screen)

        # Add components
        # main_layout.add_widget(self.header)
        main_layout.add_widget(self.screen_manager)
        main_layout.add_widget(navigation)

        return main_layout
    
    def open_explore_by_screen(self, selected):

        self.explore_by_screen.display_explore_by(selected)

        self.screen_manager.current = "explore_by"

    def open_list_screen(
            self,
            keywords=None,
            meal_types=None,
            categories=None,
            cuisines=None,
            ingredients=None
    ):

        self.switch_screen("list")
        self.list_screen.refresh_recipe_list(
            keywords=keywords,
            meal_types=meal_types,
            categories=categories,
            cuisines=cuisines,
            ingredients=ingredients
        )

    def switch_screen(self, screen_name):

        current_screen = self.screen_manager.current

        if current_screen == screen_name:
            return

        self.navigation_history.append(current_screen)

        self.screen_manager.current = screen_name

    def go_back(self):
        print(self.navigation_history)
        if not self.navigation_history:
            return

        previous_screen = self.navigation_history.pop()

        self.screen_manager.current = previous_screen

    def go_home(self):

        self.navigation_history.clear()
        self.screen_manager.current = "home"

    def show_add_recipe(self):
        self.add_recipe_screen.open_screen()



if __name__ == "__main__":
    RecipeBookApp().run()