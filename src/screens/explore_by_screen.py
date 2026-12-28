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


class ExploreByScreen(Screen, Helper):

    def __init__(self, screen_manager, **kwargs):
        super().__init__(**kwargs)

        self.screen_manager = screen_manager
        self.app = App.get_running_app()

        self.name = "explore_by"

        # Current browsing method
        self.browse_by = None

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
    # DISPLAY INITIAL explore_by
    # --------------------------------------------------

    def display_explore_by(self, browse_by):

        self.browse_by = browse_by

        # Reset selected meal type
        self.selected_meal_type_id = None
        self.selected_meal_type_name = None

        if browse_by == "category":

            self.app.header.update_header(
                title="Categories",
                left_button_text="↩",
                left_button_action=lambda instance: self.app.switch_screen("home")
            )

            self.load_explore_by_meal_type()

        elif browse_by == "cuisine":

            self.app.header.update_header(
                title="Cuisines",
                left_button_text="↩",
                left_button_action=lambda instance: self.app.switch_screen("home")
            )

            self.load_cuisine_explore_by()

    # --------------------------------------------------
    # MEAL TYPE explore_by
    # --------------------------------------------------

    def load_explore_by_meal_type(self):

        self.tile_grid.clear_widgets()

        meal_types = get_all_meal_types()

        if not meal_types:
            self.show_empty_message(
                "Not available."
            )

            return

        for meal_type in meal_types:

            meal_type_id = meal_type[0]
            meal_type_name = meal_type[1]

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
                    self.app.open_list_screen(
                        current_id,
                        current_name
                    )
            )

            self.tile_grid.add_widget(tile_widget)


    # --------------------------------------------------
    # CUISINE explore_by
    # --------------------------------------------------

    def load_cuisine_explore_by(self):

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

            # Return to meal type explore_by
            self.selected_meal_type_id = None
            self.selected_meal_type_name = None

            self.app.header.update_header(
                title="Categories",
                left_button_text="↩",
                left_button_action=lambda instance: self.app.go_home()
            )

            self.load_explore_by_meal_type()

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