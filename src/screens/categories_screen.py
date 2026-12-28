import os

from kivy.app import App
from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.scrollview import ScrollView
from kivy.uix.label import Label

from src.screens.helper import Helper
from src.database.categories import get_all_categories


class CategoriesScreen(Screen, Helper):

    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        self.app = App.get_running_app()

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

        # Category grid
        self.category_grid = GridLayout(
            cols=2,
            spacing=12,
            padding=5,
            size_hint_y=None
        )

        self.category_grid.bind(
            minimum_height=self.category_grid.setter("height")
        )

        scroll_view.add_widget(self.category_grid)

        main_layout.add_widget(scroll_view)

        self.add_widget(main_layout)

        # Load categories
        self.load_categories()

    def load_categories(self):

        # Clear existing explore_by
        self.category_grid.clear_widgets()

        # Get categories from database
        categories = get_all_categories()

        # Display message if no categories exist
        if not categories:

            self.category_grid.add_widget(
                Label(
                    text="No categories available.",
                    size_hint_y=None,
                    height=50
                )
            )

            return

        # Create category explore_by
        for category in categories:

            category_id = category[0]
            category_name = category[1]

            # Category image
            image_name = category_name.lower().replace(" ", "_")
            image_path = os.path.join(
                "assets",
                "images",
                "categories",
                f"{image_name}.png"
            )

            # Create tile
            tile = self.create_tile(
                title=category_name,
                image_path=image_path,
                on_release=lambda instance, name=category_name:
                    self.display_category(name)
            )

            self.category_grid.add_widget(tile)

    def display_category(self, category_name):

        # Update header title
        self.app.header.update_title(category_name)

        # Open selected category
        self.app.open_category(category_name)

    def on_pre_enter(self):

        # Refresh categories whenever screen is opened
        self.load_categories()