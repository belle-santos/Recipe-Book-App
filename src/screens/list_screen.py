from kivy.app import App
from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.scrollview import ScrollView
from kivy.uix.label import Label
from kivy.uix.togglebutton import ToggleButton

from src.screens.helper import Helper

from src.database import (
    get_all_meal_types,
    get_categories_by_meal_type
)

from src.database.recipes import search_recipes


class ListScreen(Screen, Helper):

    def __init__(self, screen_manager, **kwargs):
        super().__init__(**kwargs)

        self.screen_manager = screen_manager
        self.app = App.get_running_app()

        self.name = "list"

        # Currently selected meal type
        self.selected_meal_type_id = None
        self.selected_meal_type_name = None

        self.selected_category = "All Categories"

        self.last_page = None
        self.selected = []

        self.build_screen()

    def build_screen(self):

        # Main layout
        main_layout = BoxLayout(
            orientation="vertical",
            padding=15,
            spacing=10
        )

        # Horizontal category tile scrolling
        tile_scroll_view = ScrollView(
            do_scroll_x=True,
            do_scroll_y=False,
            size_hint_y=None,
            height=80,
            bar_width=5
        )

        self.tile_grid = BoxLayout(
            orientation="horizontal",
            padding=5,
            spacing=10,
            size_hint=(None, 1)
        )

        self.tile_grid.bind(
            minimum_width=self.tile_grid.setter("width")
        )

        tile_scroll_view.add_widget(self.tile_grid)

        # Vertical recipe scrolling
        recipe_scroll_view = ScrollView(
            do_scroll_x=False,
            do_scroll_y=True
        )

        self.recipe_list = BoxLayout(
            orientation="vertical",
            padding=15,
            spacing=10,
            size_hint_y=None
        )

        self.recipe_list.bind(
            minimum_height=self.recipe_list.setter("height")
        )

        recipe_scroll_view.add_widget(self.recipe_list)

        # Add content to main layout
        main_layout.add_widget(tile_scroll_view)
        main_layout.add_widget(recipe_scroll_view)
        

        self.add_widget(main_layout)


    def display_last_page():
        pass

    def display_list_screen(self, meal_type_id, meal_type_name, last_screen):

        self.meal_type_id = meal_type_id
        # Clear widgets
        self.tile_grid.clear_widgets()

        # Update header
        #TODO: Go back doesnt update header
        self.app.header.update_header(
            title=meal_type_name,
            left_button_text="↩",
            left_button_action=lambda instance: self.app.switch_screen(last_screen)
        )

        # Extract categories in the selected meal_type
        categories = get_categories_by_meal_type(self.meal_type_id)

        if not categories:

            self.show_empty_message("No categories available.")
            return

        for category in categories:

            category_id = category[0]
            category_name = category[1]

            image_name = category_name.lower().replace(" ", "_")

            image_path = (
                f"assets/images/categories/{image_name}.png"
            )

            tile_widget = self.create_tile(
                title=category_name,
                image_path=image_path,
                on_release=lambda instance,
                    current_id=category_id,
                    current_name=category_name:
                    self.select_category(
                        current_id,
                        current_name
                    ),
                horizontal=True
            )

            self.tile_grid.add_widget(tile_widget)

    def select_category(self, category_id, category_name):

        self.app.open_filtered_recipes(
            "category",
            category_id,
            category_name
        )

    def refresh_recipe_list(
            self,
            keywords=None,
            meal_types=None,
            categories=None,
            cuisines=None,
            ingredients=None
    ):

        self.tile_grid.clear_widgets()

        recipes = search_recipes(
            keywords,
            meal_types,
            categories,
            cuisines,
            ingredients
        )
        # categories = self.app.categories

        selected_category_id = None

        if self.selected_category != "All Categories":

            for category in categories:
                if category[1] == self.selected_category:
                    selected_category_id = category[0]
                    break

        displayed_recipes = 0

        for recipe in recipes:

            recipe_id = recipe[0]
            recipe_name = recipe[1] or ""
            recipe_instruction = recipe[2] or ""
            recipe_category_id = recipe[3]
            photo_path = recipe[4] if len(recipe) > 4 else None

            # Search filtering
            if self.search_text:
                if (
                    self.search_text not in recipe_name.lower()
                    and self.search_text not in recipe_instruction.lower()
                ):
                    continue

            # Category filtering
            if (
                selected_category_id is not None
                and recipe_category_id != selected_category_id
            ):
                continue

            displayed_recipes += 1

            # Recipe tile
            recipe_tile = self.create_tile(
                title=recipe_name,
                image_path=photo_path if photo_path and os.path.isfile(photo_path) else None,
                fallback_colour=(0.35, 0.45, 0.38, 1),
                on_release=lambda instance, current_id=recipe_id:
                    self.app.open_display_recipe(current_id)
            )

            recipe_tile.size_hint_y = None
            recipe_tile.height = 190

            self.tile_grid.add_widget(recipe_tile)

        # No recipes found
        if displayed_recipes == 0:

            self.tile_grid.add_widget(
                Label(
                    text="No recipes found.",
                    size_hint_y=None,
                    height=60,
                    color=(0.5, 0.5, 0.5, 1),
                    font_size=14
                )
            )



    def load_mock_content(self):

        # Dummy categories
        categories = [
            "Pasta",
            "Chicken",
            "Beef",
            "Seafood",
            "Vegetarian",
            "Cakes",
            "Cookies",
            "Desserts",
            "Breakfast"
        ]

        for category_name in categories:

            tile_widget = self.create_tile(
                title=category_name,
                fallback_colour=(0.65, 0.65, 0.65, 1),
                horizontal=True
            )

            self.tile_grid.add_widget(tile_widget)

        # Dummy recipes
        recipes = [
            "Creamy Chicken Pasta",
            "Spaghetti Bolognese",
            "Beef Stroganoff",
            "Garlic Prawns",
            "Chocolate Cake",
            "Chocolate Chip Cookies",
            "Banana Bread",
            "Homemade Pizza",
            "Chicken Curry",
            "Apple Crumble"
        ]

        for recipe_name in recipes:

            recipe_widget = Label(
                text=recipe_name,
                color=(0.1, 0.1, 0.1, 1),
                font_size=18,
                size_hint_y=None,
                height=100
            )

            self.recipe_list.add_widget(recipe_widget)