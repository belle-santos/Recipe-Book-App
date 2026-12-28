import os
from kivy.core.image import Image as CoreImage
from kivy.graphics import Color, RoundedRectangle, Line, Rectangle
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.uix.spinner import Spinner
from kivy.uix.spinner import SpinnerOption
from kivy.uix.label import Label
from kivy.uix.widget import Widget
from kivy.uix.floatlayout import FloatLayout




class Helper:

    def section_label(self, text, font_size):

        section_label = Label(
            text=text,
            font_size=font_size,
            bold=True,
            color=(0.1, 0.1, 0.1, 1),
            halign="left",
            valign="middle",
            size_hint_y=None,
            height=35
        )

        section_label.bind(
            width=lambda instance, value: setattr(
                instance, "text_size", (value, None)
            )
        )

        return section_label

    def create_rounded_button(self, text, background_colour):

        button = Button(
            text=text,
            size_hint_y=None,
            height=35,
            background_normal="",
            background_down="",
            background_color=(0, 0, 0, 0),
            color=(1, 1, 1, 1),
            font_size=16
        )

        with button.canvas.before:
            Color(*background_colour)
            button_background = RoundedRectangle(
                pos=button.pos,
                size=button.size,
                radius=[15]
            )

        with button.canvas.after:
            Color(0.7, 0.7, 0.7, 1)
            button_border = Line(
                rounded_rectangle=(
                    button.x,
                    button.y,
                    button.width,
                    button.height,
                    15
                ),
                width=1
            )

        def update_button(instance, value):
            button_background.pos = instance.pos
            button_background.size = instance.size
            button_border.rounded_rectangle = (
                instance.x,
                instance.y,
                instance.width,
                instance.height,
                15
            )

        button.bind(pos=update_button, size=update_button)

        return button


    def create_tile(
        self,
        title,
        image_path=None,
        on_release=None,
        fallback_colour=(0.85, 0.85, 0.85, 1),
        horizontal=False
    ):

        if horizontal:
            button = Button(
                text=title,
                background_normal="",
                background_down="",
                background_color=(0, 0, 0, 0),
                color=(1, 1, 1, 1),
                font_size=16,
                bold=True,
                halign="center",
                valign="middle",
                size_hint=(None, None),
                size=(80, 60),
                padding=(5,5)
            )

        else:
            button = Button(
                text=title,
                background_normal="",
                background_down="",
                background_color=(0, 0, 0, 0),
                color=(1, 1, 1, 1),
                font_size=16,
                bold=True,
                halign="center",
                valign="middle",
                size_hint=(1, None),
                height=160
            )

        button.bind(
            size=lambda instance, value: setattr(
                instance, "text_size", value
                # (instance.width - 15, instance.height - 15)
            )
        )

        # Background image or fallback colour
        if image_path and os.path.exists(image_path):

            background_texture = CoreImage(image_path).texture

            with button.canvas.before:
                Color(1, 1, 1, 1)

                button_background = RoundedRectangle(
                    texture=background_texture,
                    pos=button.pos,
                    size=button.size,
                    radius=[15]
                )

        else:

            with button.canvas.before:
                Color(*fallback_colour)

                button_background = RoundedRectangle(
                    pos=button.pos,
                    size=button.size,
                    radius=[15]
                )

        # Dark overlay
        with button.canvas.before:
            Color(0, 0, 0, 0.15)

            button_overlay = RoundedRectangle(
                pos=button.pos,
                size=button.size,
                radius=[15]
            )

        # Border
        with button.canvas.after:
            Color(0.75, 0.75, 0.75, 1)

            button_border = Line(
                rounded_rectangle=(
                    button.x,
                    button.y,
                    button.width,
                    button.height,
                    15
                ),
                width=1
            )

        # Update canvas when tile moves or resizes
        def update_button(instance, value):

            button_background.pos = instance.pos
            button_background.size = instance.size

            button_overlay.pos = instance.pos
            button_overlay.size = instance.size

            button_border.rounded_rectangle = (
                instance.x,
                instance.y,
                instance.width,
                instance.height,
                15
            )

        button.bind(pos=update_button, size=update_button)

        # Click action
        if on_release:
            button.bind(on_release=on_release)

        return button


    # def create_tile(self, category_name):

    #     button = Button(
    #         text=category_name,
    #         background_normal="",
    #         background_down="",
    #         background_color=(0, 0, 0, 0),
    #         color=(1, 1, 1, 1),
    #         font_size=16,
    #         bold=True,
    #         halign="center",
    #         valign="middle"
    #     )

    #     button.bind(
    #         size=lambda instance, value: setattr(
    #             instance, "text_size", (instance.width - 15, instance.height - 15)
    #         )
    #     )

    #     # Find category image
    #     image_name = category_name.lower().replace(" ", "_") + ".png"

    #     image_path = os.path.join(
    #         os.path.dirname(__file__),
    #         "..",
    #         "..",
    #         "assets",
    #         "images",
    #         "categories",
    #         image_name
    #     )

    #     # Background image
    #     if os.path.exists(image_path):
    #         background_texture = CoreImage(image_path).texture

    #         with button.canvas.before:
    #             Color(1, 1, 1, 1)

    #             button_background = RoundedRectangle(
    #                 texture=background_texture,
    #                 pos=button.pos,
    #                 size=button.size,
    #                 radius=[15]
    #             )
    #     else:
    #         with button.canvas.before:
    #             Color(0.85, 0.85, 0.85, 1)

    #             button_background = RoundedRectangle(
    #                 pos=button.pos,
    #                 size=button.size,
    #                 radius=[15]
    #             )

    #     # Dark overlay for readable text
    #     with button.canvas.before:
    #         Color(0, 0, 0, 0.15)

    #         button_overlay = RoundedRectangle(
    #             pos=button.pos,
    #             size=button.size,
    #             radius=[15]
    #         )

    #     # Border
    #     with button.canvas.after:
    #         Color(0.75, 0.75, 0.75, 1)

    #         button_border = Line(
    #             rounded_rectangle=(
    #                 button.x,
    #                 button.y,
    #                 button.width,
    #                 button.height,
    #                 15
    #             ),
    #             width=1
    #         )

    #     def update_button(instance, value):

    #         button_background.pos = instance.pos
    #         button_background.size = instance.size

    #         button_overlay.pos = instance.pos
    #         button_overlay.size = instance.size

    #         button_border.rounded_rectangle = (
    #             instance.x,
    #             instance.y,
    #             instance.width,
    #             instance.height,
    #             15
    #         )

    #     button.bind(pos=update_button, size=update_button)

    #     return button

    
    # def create_tile(self, category_name):

    #     button = Button(
    #         text=category_name,
    #         background_normal="",
    #         background_down="",
    #         background_color=(0, 0, 0, 0),
    #         color=(0.1, 0.1, 0.1, 1),
    #         font_size=14,
    #         halign="center",
    #         valign="middle"
    #     )

    #     # Allow text to wrap within the button
    #     button.bind(
    #         size=lambda instance, value: setattr(
    #             instance, "text_size", (instance.width - 15, instance.height - 15)
    #         )
    #     )

    #     with button.canvas.before:
    #         Color(0.96, 0.96, 0.96, 1)
    #         button_background = RoundedRectangle(
    #             pos=button.pos,
    #             size=button.size,
    #             radius=[15]
    #         )

    #     with button.canvas.after:
    #         Color(0.75, 0.75, 0.75, 1)
    #         button_border = Line(
    #             rounded_rectangle=(
    #                 button.x,
    #                 button.y,
    #                 button.width,
    #                 button.height,
    #                 15
    #             ),
    #             width=1
    #         )

        # def update_button(instance, value):
        #     button_background.pos = instance.pos
        #     button_background.size = instance.size
        #     button_border.rounded_rectangle = (
        #         instance.x,
        #         instance.y,
        #         instance.width,
        #         instance.height,
        #         15
        #     )

        # button.bind(pos=update_button, size=update_button)

        # return button

    def create_rounded_textbox(self, text, height, font_size, size_hint_y=None, size_hint_x=1):

        text_input = TextInput(
            hint_text=text,
            multiline=False,
            size_hint_y=size_hint_y,
            size_hint_x=size_hint_x,
            height=height,
            background_normal="",
            background_active="",
            background_color=(0, 0, 0, 0),
            padding=[15, 11],
            font_size=font_size
        )

        textbox_container = BoxLayout(
            size_hint_y=size_hint_y,
            size_hint_x=size_hint_x,
            height=height
        )

        with textbox_container.canvas.before:
            Color(0.95, 0.95, 0.95, 1)
            textbox_background = RoundedRectangle(
                pos=textbox_container.pos,
                size=textbox_container.size,
                radius=[15]
            )

            Color(0.7, 0.7, 0.7, 1)
            textbox_border = Line(
                rounded_rectangle=(
                    textbox_container.x,
                    textbox_container.y,
                    textbox_container.width,
                    textbox_container.height,
                    15
                ),
                width=1
            )

        def update_textbox(instance, value):

            textbox_background.pos = instance.pos
            textbox_background.size = instance.size

            textbox_border.rounded_rectangle = (
                instance.x,
                instance.y,
                instance.width,
                instance.height,
                15
            )

        textbox_container.bind(
            pos=update_textbox,
            size=update_textbox
        )

        textbox_container.add_widget(text_input)

        return text_input, textbox_container

    def create_rounded_spinner(self, text, values, height=40, font_size=14, size_hint_x=1):

        spinner = Spinner(
            text=text,
            values=values,
            size_hint_x=size_hint_x,
            size_hint_y=None,
            height=height,
            background_normal="",
            background_down="",
            background_color=(0, 0, 0, 0),
            color=(1, 1, 1, 1),
            font_size=font_size,
            option_cls="RoundedSpinnerOption"
        )

        with spinner.canvas.before:
            Color(0.2, 0.5, 0.8, 0.8)
            spinner_background = RoundedRectangle(
                pos=spinner.pos,
                size=spinner.size,
                radius=[15]
            )

        with spinner.canvas.after:
            Color(0.7, 0.7, 0.7, 1)
            spinner_border = Line(
                rounded_rectangle=(
                    spinner.x,
                    spinner.y,
                    spinner.width,
                    spinner.height,
                    15
                ),
                width=1
            )

        def update_spinner(instance, value):

            spinner_background.pos = instance.pos
            spinner_background.size = instance.size

            spinner_border.rounded_rectangle = (
                instance.x,
                instance.y,
                instance.width,
                instance.height,
                15
            )

        spinner.bind(pos=update_spinner, size=update_spinner)

        return spinner

    def create_header(
            self, 
            title, 
            left_button_text="↩", 
            left_button_action=None, 
            right_button_text=None,
            right_button_action=None
    ):

        header_container = BoxLayout(
            orientation="vertical",
            size_hint_y=None,
            height=55,
            spacing=0
        )

        # Header row
        header = FloatLayout(
            size_hint_y=None,
            height=50
        )

        # Left button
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
        else:
            left_button.bind(on_release=lambda instance: self.app.go_home())

        header.add_widget(left_button)

        # Right button
        if right_button_text and right_button_action is not None:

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
            right_button.bind(on_release=right_button_action)
            header.add_widget(right_button)

        # Centred title
        page_title = Label(
            text=title,
            font_size=22,
            bold=True,
            color=(0.1, 0.1, 0.1, 1),
            size_hint=(1, 1),
            pos_hint={"center_x": 0.5, "center_y": 0.5}
        )

        header.add_widget(page_title)

        header_container.add_widget(header)

        # Grey underline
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

        header_container.add_widget(underline)
        header_container.title_label = page_title

        return header_container

class RoundedSpinnerOption(SpinnerOption):

    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        self.background_normal = ""
        self.background_down = ""
        self.background_color = (0, 0, 0, 0)
        self.height = 35

        with self.canvas.before:
            Color(0.2, 0.5, 0.8, 0.8)
            self.option_background = RoundedRectangle(
                pos=self.pos,
                size=self.size,
                radius=[15]
            )

            Color(0.7, 0.7, 0.7, 1)
            self.option_border = Line(
                rounded_rectangle=(
                    self.x,
                    self.y,
                    self.width,
                    self.height,
                    15
                ),
                width=1
            )

        self.bind(pos=self.update_option, size=self.update_option)

    def update_option(self, instance, value):

        self.option_background.pos = instance.pos
        self.option_background.size = instance.size

        self.option_border.rounded_rectangle = (
            instance.x,
            instance.y,
            instance.width,
            instance.height,
            12
        )