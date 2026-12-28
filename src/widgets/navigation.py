from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button


class Navigation(BoxLayout):

    def __init__(self, screen_manager, **kwargs):
        super().__init__(**kwargs)

        self.screen_manager = screen_manager

        self.orientation = "horizontal"
        self.size_hint_y = None
        self.height = 50

        # Navigation buttons
        self.buttons = {}

        self.create_button("", "home")
        self.create_button("", "new_recipe")
        self.create_button("", "search")
        self.create_button("", "meal_plan")
        self.create_button("", "shopping_list")

        # Listen for screen changes
        self.screen_manager.bind(
            current=self.update_active_button
        )

        # Set initial active button
        self.update_active_button(
            self.screen_manager,
            self.screen_manager.current
        )

    def create_button(self, text, screen_name):

        button = Button(
            text=text,
            font_name="seguisym.ttf",
            font_size=20,
            background_normal="",
            background_color=(0.15, 0.15, 0.15, 1),
            color=(0.6, 0.6, 0.6, 1)
        )

        button.bind(
            on_release=lambda instance: self.app.switch_screen(screen_name)
        )

        self.buttons[screen_name] = button

        self.add_widget(button)

    def switch_screen(self, screen_name):

        self.screen_manager.current = screen_name

    def update_active_button(self, instance, current_screen):

        for screen_name, button in self.buttons.items():

            if screen_name == current_screen:

                # Active button
                button.color = (1, 1, 1, 1)
                button.background_color = (0.25, 0.45, 0.35, 1)

            else:

                # Inactive button
                button.color = (0.6, 0.6, 0.6, 1)
                button.background_color = (0.15, 0.15, 0.15, 1)