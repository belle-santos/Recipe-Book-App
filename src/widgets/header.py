from kivy.uix.boxlayout import BoxLayout
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.widget import Widget
from kivy.graphics import Color, Rectangle


class Header(BoxLayout):

    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        self.orientation = "vertical"
        self.size_hint_y = None
        self.height = 55

        # Header row
        self.header = FloatLayout(
            size_hint_y=None,
            height=50
        )

        self.add_widget(self.header)

        # Underline
        underline = Widget(
            size_hint_y=None,
            height=1
        )

        with underline.canvas:
            Color(0.8, 0.8, 0.8, 1)
            underline.rectangle = Rectangle(
                pos=underline.pos,
                size=underline.size
            )

        underline.bind(
            pos=lambda instance, value: setattr(
                instance.rectangle, "pos", instance.pos
            ),
            size=lambda instance, value: setattr(
                instance.rectangle, "size", instance.size
            )
        )

        self.add_widget(underline)

        self.update_header(
            title="Home",
            left_button_text=None
        )

    def update_header(
            self,
            title,
            left_button_text="↩",
            left_button_action=None,
            right_button_text=None,
            right_button_action=None
    ):

        # Clear previous header contents
        self.header.clear_widgets()

        # Left button
        if left_button_text is not None:

            left_button = Button(
                text=left_button_text,
                font_name="seguisym.ttf",
                font_size=28,
                color=(0.1, 0.1, 0.1, 1),
                background_normal="",
                background_down="",
                background_color=(0, 0, 0, 0),
                size_hint=(None, None),
                size=(40, 50),
                pos_hint={"x": 0, "center_y": 0.5}
            )

            if left_button_action is not None:
                left_button.bind(on_release=left_button_action)

            self.header.add_widget(left_button)

        # Right button
        if right_button_text is not None:

            right_button = Button(
                text=right_button_text,
                font_name="seguisym.ttf",
                font_size=28,
                color=(0.1, 0.1, 0.1, 1),
                background_normal="",
                background_down="",
                background_color=(0, 0, 0, 0),
                size_hint=(None, None),
                size=(40, 50),
                pos_hint={"right": 1, "center_y": 0.5}
            )

            if right_button_action is not None:
                right_button.bind(
                    on_release=right_button_action
                )

            self.header.add_widget(right_button)
        
        # Centred title
        page_title = Label(
            text=title,
            font_size=22,
            bold=True,
            color=(0.1, 0.1, 0.1, 1),
            size_hint=(1, 1),
            pos_hint={"center_x": 0.5, "center_y": 0.5}
        )

        self.header.add_widget(page_title)