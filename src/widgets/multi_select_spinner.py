from kivy.properties import ListProperty, NumericProperty
from kivy.uix.button import Button
from kivy.uix.dropdown import DropDown
from kivy.uix.togglebutton import ToggleButton


class MultiSelectSpinner(Button):

    values = ListProperty([])
    selected_values = ListProperty([])
    option_height = NumericProperty(40)

    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        self.dropdown = DropDown()

        # Match the old Spinner appearance
        self.background_normal = ""
        self.background_down = ""
        self.background_color = (0.90, 0.90, 0.90, 1)
        self.color = (0.15, 0.15, 0.15, 1)

        self.bind(on_release=self.toggle_dropdown)
        self.bind(values=self.update_dropdown)
        self.bind(selected_values=self.update_selected_text)

        self.update_dropdown()

    def toggle_dropdown(self, *args):

        if self.dropdown.parent:
            self.dropdown.dismiss()
        else:
            self.dropdown.open(self)

    def update_dropdown(self, *args):

        self.dropdown.clear_widgets()

        for value in self.values:

            option = ToggleButton(
                text=value,
                size_hint_y=None,
                height=self.option_height,
                group=None,
                state=(
                    "down"
                    if value in self.selected_values
                    else "normal"
                ),
                background_normal="",
                background_down="",
                color=(0.15, 0.15, 0.15, 1)
            )

            option.bind(
                state=lambda instance, state: self.update_option_colour(
                    instance,
                    state
                )
            )

            # Set initial colour
            self.update_option_colour(option, option.state)

            option.bind(
                state=lambda instance, state: self.select_value(
                    instance.text,
                    state
                )
            )

            self.dropdown.add_widget(option)

    def select_value(self, value, state):

        selected_values = list(self.selected_values)

        if state == "down":

            if value not in selected_values:
                selected_values.append(value)

        else:

            if value in selected_values:
                selected_values.remove(value)

        self.selected_values = selected_values

    def update_selected_text(self, *args):

        if self.selected_values:
            self.text = ", ".join(self.selected_values)
        else:
            self.text = "Category"

    def clear_selection(self):

        self.selected_values = []

        for option in self.dropdown.container.children:
            option.state = "normal"

    def update_option_colour(self, instance, state):

        if state == "down":
            instance.background_color = (0.2, 0.5, 0.8, 1)

        else:
            instance.background_color = (0.9, 0.9, 0.9, 1)