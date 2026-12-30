from kivy.graphics import Color, RoundedRectangle, Line, Rectangle
from kivy.uix.spinner import Spinner
from kivy.uix.spinner import SpinnerOption

class RoundedSpinner(Spinner):

    class RoundedSpinnerOption(SpinnerOption):

        def __init__(self, **kwargs):
            super().__init__(**kwargs)

            # Remove the default button background.
            self.background_normal = ""
            self.background_down = ""
            self.background_color = (0, 0, 0, 0)

            # Set the height of each dropdown option.
            self.height = 30

            # Draw the dropdown option background and border.
            with self.canvas.before:

                Color(0.2, 0.5, 0.8, 0.8)

                self.option_background = RoundedRectangle(
                    pos=self.pos,
                    size=self.size,
                    radius=[10]
                )

                Color(0.7, 0.7, 0.7, 1)

                self.option_border = Line(
                    rounded_rectangle=(
                        self.x,
                        self.y,
                        self.width,
                        self.height,
                        10
                    ),
                    width=1
                )

            # Update the background and border when the option moves or resizes.
            self.bind(
                pos=self.update_option,
                size=self.update_option
            )

        def update_option(self, instance, value):

            self.option_background.pos = instance.pos
            self.option_background.size = instance.size

            self.option_border.rounded_rectangle = (
                instance.x,
                instance.y,
                instance.width,
                instance.height,
                10
            )

    def __init__(
            self,
            text="",
            values=(),
            height=35,
            font_size=16,
            size_hint_x=1,
            **kwargs
        ):

        # Initialise the main spinner.
        super().__init__(
            text=text,
            values=values,
            size_hint_x=size_hint_x,
            size_hint_y=None,
            height=height,
            font_size=font_size,
            option_cls=self.RoundedSpinnerOption,
            background_normal="",
            background_down="",
            background_color=(0, 0, 0, 0),
            color=(1, 1, 1, 1),
            **kwargs
        )

        # Draw the main spinner background.
        with self.canvas.before:

            Color(0.2, 0.5, 0.8, 0.8)

            self.spinner_background = RoundedRectangle(
                pos=self.pos,
                size=self.size,
                radius=[10]
            )

        # Draw the main spinner border.
        with self.canvas.after:

            Color(0.7, 0.7, 0.7, 1)

            self.spinner_border = Line(
                rounded_rectangle=(
                    self.x,
                    self.y,
                    self.width,
                    self.height,
                    10
                ),
                width=1
            )

        # Update the background and border when the spinner moves or resizes.
        self.bind(
            pos=self.update_spinner,
            size=self.update_spinner
        )

    def update_spinner(self, instance, value):

        self.spinner_background.pos = instance.pos
        self.spinner_background.size = instance.size

        self.spinner_border.rounded_rectangle = (
            instance.x,
            instance.y,
            instance.width,
            instance.height,
            10
        )