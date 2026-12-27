from kivy.app import App
from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.scrollview import ScrollView
from kivy.uix.label import Label

from src.screens.helper import Helper

from src.database import (
    get_all_meal_types,
    get_categories_by_meal_type
)


class TileScreen(Screen, Helper):

    def __init__(self, screen_manager, **kwargs):
        super().__init__(**kwargs)

        self.screen_manager = screen_manager
        self.app = App.get_running_app()

        # Current browsing method
        self.tile_type = None

        # Currently selected meal type
        self.selected_meal_type_id = None
        self.selected_meal_type_name = None

        self.build_screen()

    def build_screen(self):

        # Main layout
        main_layout = BoxLayout(
            orientation="vertical",
            padding=15,
            spacing=10
        )

        # Scrollable content
        scroll_view = ScrollView(
            do_scroll_x=False
        )

        # Tile grid
        self.tile_grid = GridLayout(
            cols=2,
            spacing=12,
            padding=5,
            size_hint_y=None
        )

        self.tile_grid.bind(
            minimum_height=self.tile_grid.setter("height")
        )

        scroll_view.add_widget(self.tile_grid)

        main_layout.add_widget(scroll_view)

        self.add_widget(main_layout)

    # --------------------------------------------------
    # DISPLAY INITIAL TILES
    # --------------------------------------------------

    def display_tiles(self, tile_type):

        self.tile_type = tile_type

        # Reset selected meal type
        self.selected_meal_type_id = None
        self.selected_meal_type_name = None

        if tile_type == "category":

            self.app.header.update_header(
                title="Categories",
                left_button_text="↩",
                left_button_action=lambda instance: self.switch_screen("home")
            )

            self.load_meal_type_tiles()

        elif tile_type == "cuisine":

            self.app.header.update_header(
                title="Cuisines",
                left_button_text="↩",
                left_button_action=lambda instance: self.switch_screen("home")
            )

            self.load_cuisine_tiles()

    # --------------------------------------------------
    # MEAL TYPE TILES
    # --------------------------------------------------

    # def load_meal_type_tiles(self):

    #     self.tile_grid.clear_widgets()

    #     meal_types = get_all_meal_types()

    #     if not meal_types:

    #         self.show_empty_message(
    #             "No meal types available."
    #         )

    #         return

    #     for meal_type in meal_types:

    #         meal_type_id = meal_type[0]
    #         meal_type_name = meal_type[1]

    #         image_name = meal_type_name.lower().replace(" ", "_")

    #         image_path = (
    #             f"assets/images/meal_types/{image_name}.png"
    #         )

    #         tile_widget = self.create_tile(
    #             title=meal_type_name,
    #             image_path=image_path,
    #             on_release=lambda instance,
    #                 current_id=meal_type_id,
    #                 current_name=meal_type_name:
    #                 self.select_meal_type(
    #                     current_id,
    #                     current_name
    #                 )
    #         )

    #         self.tile_grid.add_widget(tile_widget)

    def load_meal_type_tiles(self):

        print("\n--- LOADING MEAL TYPE TILES ---")

        self.tile_grid.clear_widgets()

        meal_types = get_all_meal_types()

        print("Meal types returned:", meal_types)
        print("Number of meal types:", len(meal_types))

        if not meal_types:

            self.show_empty_message("No meal types available.")
            return

        for meal_type in meal_types:

            meal_type_id = meal_type[0]
            meal_type_name = meal_type[1]

            print("Creating tile:", meal_type_name)

            image_name = meal_type_name.lower().replace(" ", "_")

            image_path = (
                f"assets/images/meal_types/{image_name}.png"
            )

            tile_widget = self.create_tile(
                title=meal_type_name,
                image_path=image_path,
                on_release=lambda instance,
                    current_id=meal_type_id,
                    current_name=meal_type_name:
                    self.select_meal_type(current_id, current_name)
            )

            print("Tile widget created:", tile_widget)

            self.tile_grid.add_widget(tile_widget)

        print("Widgets in tile grid:", len(self.tile_grid.children))
        print("--- FINISHED LOADING TILES ---\n")
        # --------------------------------------------------
        # SELECT MEAL TYPE
        # --------------------------------------------------

        def select_meal_type(self, meal_type_id, meal_type_name):

            self.selected_meal_type_id = meal_type_id
            self.selected_meal_type_name = meal_type_name

            self.app.header.update_header(
                title=meal_type_name,
                left_button_text="↩",
                left_button_action=lambda instance: self.load_previous_level()
            )

            self.load_category_tiles()

    # --------------------------------------------------
    # CATEGORY TILES
    # --------------------------------------------------

    def load_category_tiles(self):

        self.tile_grid.clear_widgets()

        categories = get_categories_by_meal_type(
            self.selected_meal_type_id
        )

        if not categories:

            self.show_empty_message(
                "No categories available."
            )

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
                    )
            )

            self.tile_grid.add_widget(tile_widget)

    # --------------------------------------------------
    # SELECT CATEGORY
    # --------------------------------------------------

    def select_category(self, category_id, category_name):

        self.app.open_filtered_recipes(
            "category",
            category_id,
            category_name
        )

    # --------------------------------------------------
    # CUISINE TILES
    # --------------------------------------------------

    def load_cuisine_tiles(self):

        self.tile_grid.clear_widgets()

        # Cuisine browsing will be implemented once
        # the cuisines database functions are available.

        self.show_empty_message(
            "Cuisine browsing is not available yet."
        )

    # --------------------------------------------------
    # BACK NAVIGATION
    # --------------------------------------------------

    def load_previous_level(self):

        if self.selected_meal_type_id is not None:

            # Return to meal type tiles
            self.selected_meal_type_id = None
            self.selected_meal_type_name = None

            self.app.header.update_header(
                title="Categories",
                left_button_text="↩",
                left_button_action=lambda instance: self.app.go_home()
            )

            self.load_meal_type_tiles()

        else:

            self.app.go_home()

    # --------------------------------------------------
    # EMPTY MESSAGE
    # --------------------------------------------------

    def show_empty_message(self, message):

        self.tile_grid.add_widget(
            Label(
                text=message,
                size_hint_y=None,
                height=50,
                color=(0.2, 0.2, 0.2, 1)
            )
        )

    def switch_screen(self, screen_name):

        self.screen_manager.current = screen_name