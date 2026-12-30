from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.scrollview import ScrollView
from kivy.uix.label import Label
from kivy.app import App

from src.widgets.header import Header

from src.database import (
    get_all_meal_types,
    get_categories_by_meal_type
)


class HomeScreen(Screen):

    def __init__(self, screen_manager, **kwargs):
        super().__init__(**kwargs)
        self.screen_manager = screen_manager
        self.app = App.get_running_app()
        self.name = "home"
        self.build_screen()
        self.selected_option = None
        

    def build_screen(self):

        # Main layout
        self.main_layout = BoxLayout(
            orientation="vertical",
            padding=15,
            spacing=10
        )

        # Add header
        self.header = Header(title="Home")
        self.main_layout.add_widget(self.header)

        # Scrollable content
        scroll_view = ScrollView(
            do_scroll_x=False
        )

        # Vertical button container
        self.button_layout = BoxLayout(
            orientation="vertical",
            spacing=15,
            padding=[0, 5],
            size_hint_y=None
        )

        # Introduction
        heading = Label(
            text="Explore Recipes",
            font_size=18,
            bold=True,
            color=(0.15, 0.15, 0.15, 1),
            size_hint_y=None,
            height=30,
            halign="left",
            valign="middle"
        )

        heading.bind(
            size=lambda instance, value: setattr(
                instance, "text_size", value
            )
        )

        self.button_layout.add_widget(heading)

        self.button_layout.bind(
            minimum_height=self.button_layout.setter("height")
        )

        # Browse options
        browse_options = [
            "By Category",
            "By Cuisine",
            "By Ingredients",
            "By Meal Type",
            "Favourites",
            "All Recipes"
        ]

        # TODO: Use create_tile?
        # Pick colour or background?
        # Link buttons

        # Create buttons
        for option in browse_options:

            button = Button(
                text=option,
                size_hint_y=None,
                height=70,
                font_size=18,
                bold=True,
                background_normal="",
                background_color=(0.90, 0.90, 0.90, 1),
                color=(0.15, 0.15, 0.15, 1)
            )

            button.bind(
                on_release=lambda instance, selected_option=option:
                    self.select_browse_option(selected_option)
            )

            self.button_layout.add_widget(button)

        scroll_view.add_widget(self.button_layout)

        self.main_layout.add_widget(scroll_view)

        self.add_widget(self.main_layout)

    def select_browse_option(self, option):

        self.selected_option = option
        
        if self.selected_option == "By Category":

            self.app.switch_screen("explore_by_categories")

        # else:
        #     self.app.open_list_screen()
        # elif option == "By Cuisine":

        #     self.app.open_explore_by_screen("cuisine")