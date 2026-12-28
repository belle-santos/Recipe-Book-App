from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.scrollview import ScrollView
from kivy.uix.label import Label
from kivy.app import App


class HomeScreen(Screen):

    def __init__(self, screen_manager, **kwargs):
        super().__init__(**kwargs)
        self.screen_manager = screen_manager
        self.app = App.get_running_app()
        self.name = "home"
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

        # Vertical button container
        button_layout = BoxLayout(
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

        button_layout.add_widget(heading)

        button_layout.bind(
            minimum_height=button_layout.setter("height")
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

            button_layout.add_widget(button)

        scroll_view.add_widget(button_layout)

        main_layout.add_widget(scroll_view)

        self.add_widget(main_layout)

    def select_browse_option(self, option):

        if option == "By Category":

            self.app.open_explore_by_screen("category")

        elif option == "By Cuisine":

            self.app.open_explore_by_screen("cuisine")
    
    def on_pre_enter(self):

        app = App.get_running_app()

        app.header.update_header(
            title="Home",
            left_button_text=None
        )
