
from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.scrollview import ScrollView
from kivy.uix.label import Label
from kivy.uix.image import Image
from kivy.uix.widget import Widget
from kivy.uix.behaviors import ButtonBehavior
from kivy.graphics import Color, RoundedRectangle
from kivy.metrics import dp
from kivy.app import App

from src.widgets.header import Header

from src.database import (
    get_all_cuisines,
    get_categories_by_meal_type,
    search_recipes,
    get_all_ingredients
)


class RoundedFilterButton(Button):

    def __init__(self, text, selected=False, **kwargs):
        super().__init__(**kwargs)

        self.text = text
        self.selected = selected

        self.size_hint = (None, None)
        self.size = (dp(110), dp(38))

        self.background_normal = ""
        self.background_down = ""
        self.background_color = (0, 0, 0, 0)

        self.color = (
            (1, 1, 1, 1)
            if selected
            else (0.15, 0.15, 0.15, 1)
        )

        with self.canvas.before:
            self.background_colour = Color(
                *( (0.25, 0.45, 0.75, 1) if selected
                   else (0.90, 0.90, 0.90, 1) )
            )

            self.background_rectangle = RoundedRectangle(
                pos=self.pos,
                size=self.size,
                radius=[dp(18)]
            )

        self.bind(
            pos=self.update_background,
            size=self.update_background
        )

    def update_background(self, *args):

        self.background_rectangle.pos = self.pos
        self.background_rectangle.size = self.size

    def update_selection(self, selected):

        self.selected = selected

        self.background_colour.rgba = (
            (0.25, 0.45, 0.75, 1)
            if selected
            else (0.90, 0.90, 0.90, 1)
        )

        self.color = (
            (1, 1, 1, 1)
            if selected
            else (0.15, 0.15, 0.15, 1)
        )


class RecipeCard(ButtonBehavior, BoxLayout):

    def __init__(self, recipe, **kwargs):
        super().__init__(**kwargs)

        self.recipe = recipe

        self.orientation = "horizontal"
        self.size_hint_y = None
        self.height = dp(105)
        self.spacing = dp(12)
        self.padding = dp(10)

        with self.canvas.before:
            Color(0.95, 0.95, 0.95, 1)

            self.background_rectangle = RoundedRectangle(
                pos=self.pos,
                size=self.size,
                radius=[dp(15)]
            )

        self.bind(
            pos=self.update_background,
            size=self.update_background
        )

        recipe_photo = recipe[3]

        if recipe_photo:
            self.add_widget(
                Image(
                    source=recipe_photo,
                    size_hint=(None, 1),
                    width=dp(85),
                    allow_stretch=True,
                    keep_ratio=True
                )
            )

        else:
            self.add_widget(
                Widget(
                    size_hint=(None, 1),
                    width=dp(85)
                )
            )

        recipe_name = Label(
            text=recipe[1],
            color=(0.15, 0.15, 0.15, 1),
            font_size=18,
            halign="left",
            valign="middle"
        )

        recipe_name.bind(
            size=lambda instance, value:
            setattr(instance, "text_size", value)
        )

        self.add_widget(recipe_name)

    def update_background(self, *args):

        self.background_rectangle.pos = self.pos
        self.background_rectangle.size = self.size


class ListScreen(Screen):

    def __init__(self, screen_manager, **kwargs):
        super().__init__(**kwargs)

        self.name = "list"

        self.screen_manager = screen_manager
        self.app = App.get_running_app()

        # Exploration mode
        self.explore_by = None
        self.selected_meal_type = None

        # Selected filters
        self.selected_filters = []

        # Build screen
        self.build()

    # --------------------------------------------------
    # BUILD
    # --------------------------------------------------

    def build(self):

        self.main_layout = BoxLayout(
            orientation="vertical",
            padding=15,
            spacing=10
        )

        # Header
        self.header = Header(
            title="Recipes",
            left_button_text="↩",
            left_button_action=lambda instance: self.app.go_back()
        )

        self.main_layout.add_widget(self.header)

        # Horizontal filter scroll
        self.filter_scroll = ScrollView(
            size_hint_y=None,
            height=dp(58),
            do_scroll_y=False,
            do_scroll_x=True,
            bar_width=0
        )

        self.filter_layout = BoxLayout(
            orientation="horizontal",
            size_hint=(None, 1),
            spacing=dp(10),
            padding=[dp(12), dp(8)]
        )

        self.filter_layout.bind(
            minimum_width=self.filter_layout.setter("width")
        )

        self.filter_scroll.add_widget(self.filter_layout)

        self.main_layout.add_widget(self.filter_scroll)

        # Vertical recipe scroll
        self.recipe_scroll = ScrollView(
            do_scroll_y=True,
            do_scroll_x=False,
            bar_width=dp(3)
        )

        self.recipe_layout = BoxLayout(
            orientation="vertical",
            size_hint_y=None,
            spacing=dp(12),
            padding=[dp(12), dp(12)]
        )

        self.recipe_layout.bind(
            minimum_height=self.recipe_layout.setter("height")
        )

        self.recipe_scroll.add_widget(self.recipe_layout)

        self.main_layout.add_widget(self.recipe_scroll)

        self.add_widget(self.main_layout)

    # --------------------------------------------------
    # REFRESH FILTERS
    # --------------------------------------------------

    def refresh_filters(self):

        self.filter_layout.clear_widgets()

        if self.explore_by == "By Cuisine":
            filter_options = get_all_cuisines()

        elif self.explore_by == "By Category":
            filter_options = get_categories_by_meal_type(
                meal_type_name=self.selected_meal_type
            )

        # TODO: Edit ingredient filters shown
        elif self.explore_by == "By Ingredient":
            filter_options = get_all_ingredients()
            print(filter_options)


        else:
            self.main_layout.remove_widget(self.filter_scroll)
            filter_options = []

        for filter_option in filter_options:

            filter_name = filter_option[1]

            button = RoundedFilterButton(
                text=filter_name,
                selected=filter_name in self.selected_filters
            )

            button.bind(
                on_release=lambda instance, name=filter_name:
                self.toggle_filter(name, instance)
            )

            self.filter_layout.add_widget(button)

    # --------------------------------------------------
    # REFRESH RECIPES
    # --------------------------------------------------

    def refresh_recipes(self):

        self.recipe_layout.clear_widgets()

        if self.explore_by == "By Cuisine":

            recipes = search_recipes(
                cuisines=self.selected_filters
            )

        elif self.explore_by == "By Category":

            recipes = search_recipes(
                meal_types=[self.selected_meal_type],
                categories=self.selected_filters
            )

        elif self.explore_by == "By Ingredient":
            recipes = search_recipes(
                ingredients=self.selected_filters
            )

        # TODO: Link explore by favourites
        elif self.explore_by == "Favourites":
            recipes = []

            message = Label(
            text="Recipe Favourites is not available.",
            font_size=18,
            color=(0.15, 0.15, 0.15, 1),
            size_hint_y=None,
            height=30,
            halign="left",
            valign="middle"
        )
            self.recipe_layout.add_widget(message)

        else:
            recipes = search_recipes()

        for recipe in recipes:

            recipe_card = RecipeCard(recipe)

            recipe_card.bind(
                on_release=lambda instance:
                self.open_recipe(instance.recipe)
            )

            self.recipe_layout.add_widget(recipe_card)

    # --------------------------------------------------
    # REFRESH PAGE
    # --------------------------------------------------

    def refresh_page(self):

        self.refresh_filters()
        self.refresh_recipes()

    # --------------------------------------------------
    # SHOW SCREEN
    # --------------------------------------------------

    def show(self, explore_by, meal_type=None):

        self.explore_by = explore_by
        self.selected_meal_type = meal_type

        self.selected_filters = []

        if meal_type is None:
            self.header.update_title(
                explore_by
                )
        else:
            self.header.update_title(
                "By Category: " + meal_type.title()
                )
            
        self.refresh_page()

        self.screen_manager.current = "list"

    # --------------------------------------------------
    # FILTER SELECTION
    # --------------------------------------------------

    def toggle_filter(self, filter_name, button):

        if filter_name in self.selected_filters:

            self.selected_filters.remove(filter_name)
            button.update_selection(False)

        else:

            self.selected_filters.append(filter_name)
            button.update_selection(True)

        self.refresh_recipes()

    # --------------------------------------------------
    # OPEN RECIPE
    # --------------------------------------------------

    def open_recipe(self, recipe):

        recipe_id = recipe[0]

        print("Selected recipe:", recipe_id)

        # Connect to DisplayRecipeScreen here.
