
import re

from kivy.app import App
from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.scrollview import ScrollView
from kivy.uix.popup import Popup
from kivy.uix.spinner import Spinner

from src.screens.helper import Helper
from src.widgets import (
    Header,
    MultiSelectSpinner,
    RoundedSpinner
)

from src.database import (
    add_recipe,
    get_all_meal_types,
    get_all_cuisines,
    get_all_categories,
    get_categories_by_meal_type
    #get_recipe
)


class AddRecipeScreen(Screen, Helper):

    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        self.app = App.get_running_app()

        self.selected_photo_path = None
        self.recipe_id = None

        self.name = "new_recipe"

        self.build_screen()

    def build_screen(self):

        main_layout = BoxLayout(
            orientation="vertical",
            padding=15,
            spacing=10
        )

        # Add header
        self.header = Header(
            title="New Recipe",
            left_button_text="↩",
            left_button_action=lambda instance:self.app.go_back()
        )

        main_layout.add_widget(self.header)

        # SCROLLABLE FORM

        form_layout = BoxLayout(
            orientation="vertical",
            padding=5,
            spacing=10,
            size_hint_y=None
        )

        form_layout.bind(
            minimum_height=form_layout.setter("height")
        )

        # RECIPE NAME

        self.name_input, name_input_container = self.create_rounded_textbox(
            "Name...",
            45,
            20
        )

        form_layout.add_widget(name_input_container)

        # Meal Type and Cuisine Spinner
        meal_type_cuisine_row = BoxLayout(
            orientation="horizontal",
            size_hint_y=None,
            height=35,
            spacing=5
        )

        meal_type_options = [
            meal_type[1]
            for meal_type in get_all_meal_types()
        ]
        
        self.meal_type_spinner = RoundedSpinner(
            text="Select Meal Type",
            values=meal_type_options
        )

        cuisine_options = [
            cuisine[1] 
            for cuisine in get_all_cuisines()
        ]

        self.cuisine_spinner = Spinner(
            text="Select Cuisine",
            values=cuisine_options,
            size_hint_x=1,
            size_hint_y=None,
            height=35,
            font_size=16
        )

        self.meal_type_spinner.bind(text=self.update_category_options)
        meal_type_cuisine_row.add_widget(self.meal_type_spinner)
        meal_type_cuisine_row.add_widget(self.cuisine_spinner)
        form_layout.add_widget(meal_type_cuisine_row)

        # Category Spinner
        category_row = BoxLayout(
            orientation="horizontal",
            size_hint_y=None,
            height=35,
            spacing=5
        )

        category_label = Label(
            text="Categories:",
            font_size=16,
            bold=True,
            color=(0.15, 0.15, 0.15, 1),
            size_hint_y=None,
            size_hint_x=0.25,
            height=35,
            halign="left",
            valign="middle"
        )

        category_options = []

        self.category_spinner = MultiSelectSpinner(
            text="",
            values=category_options,
            size_hint_y=None,
            size_hint_x=0.75,
            height=35,
            font_size=14
        )

        category_row.add_widget(category_label)
        category_row.add_widget(self.category_spinner)

        form_layout.add_widget(category_row)

        # INGREDIENTS HEADING
        ingredients_label = Label(
            text="Ingredients",
            font_size=16,
            halign="left",
            valign="middle",
            size_hint_y=None,
            height=35,
            bold=True,
            color=(0.1, 0.1, 0.1, 1)
        )

        ingredients_label.bind(
            size=lambda instance, value: setattr(
                instance,
                "text_size",
                value
            )
        )

        form_layout.add_widget(ingredients_label)

        # INGREDIENTS INPUT
        self.ingredients_input, ingredients_container = self.create_rounded_textbox(
            text="2 cups flour\n1 tsp vanilla extract\n3 large eggs",
            height=220,
            font_size=14
        )

        self.ingredients_input.multiline = True
        self.ingredients_input.size_hint_y = 1
        self.ingredients_input.padding = [15, 15]

        ingredients_container.height = 220

        form_layout.add_widget(ingredients_container)

        # INSTRUCTIONS HEADING
        instruction_label = Label(
            text="Instructions",
            font_size=16,
            halign="left",
            valign="middle",
            size_hint_y=None,
            height=35,
            bold=True,
            color=(0.1, 0.1, 0.1, 1)
        )

        instruction_label.bind(
            size=lambda instance, value: setattr(
                instance,
                "text_size",
                value
            )
        )

        form_layout.add_widget(instruction_label)

        # INSTRUCTIONS INPUT
        self.instruction_input, instruction_container = self.create_rounded_textbox(
            "Enter cooking instructions...",
            220,
            14
        )

        self.instruction_input.multiline = True
        self.instruction_input.size_hint_y = 1
        self.instruction_input.padding = [15, 15]

        instruction_container.height = 220

        form_layout.add_widget(instruction_container)

        # ERROR MESSAGE

        self.message_label = Label(
            text="",
            size_hint_y=None,
            height=40,
            color=(0.8, 0.1, 0.1, 1)
        )

        form_layout.add_widget(self.message_label)

        # SCROLL VIEW
        scroll_view = ScrollView()
        scroll_view.add_widget(form_layout)
        main_layout.add_widget(scroll_view)

        # SAVE BUTTON
        save_button = self.create_rounded_button(
            "Save",
            (0.2, 0.5, 0.8, 0.8)
        )

        save_button.bind(
            on_release=self.save_recipe
        )

        main_layout.add_widget(save_button)

        # FORM POPUP
        self.add_widget(main_layout)

    def save_recipe(self, *args):

        # GET RECIPE DETAILS

        recipe_name = self.name_input.text.strip()
        instruction = self.instruction_input.text.strip()

        category_names = self.category_spinner.selected_values

        # VALIDATE RECIPE NAME

        if not recipe_name:
            print("Please enter a recipe name.")
            return

        # VALIDATE INSTRUCTIONS

        if not instruction:
            print("Please enter the cooking instructions.")
            return

        # VALIDATE CATEGORIES

        if not category_names:
            print("Please select at least one category.")
            return

        # COLLECT INGREDIENTS

        ingredients = []

        for ingredient_line in self.ingredients_input.text.splitlines():

            ingredient_line = ingredient_line.strip()

            if not ingredient_line:
                continue

            ingredient_match = re.match(
                r"^(\d+(?:\.\d+)?)(?:\s*)([a-zA-Z]+)\s+(.+)$",
                ingredient_line
            )

            if not ingredient_match:
                print(f"Invalid ingredient format: {ingredient_line}")
                return

            quantity_text, unit, ingredient_name = ingredient_match.groups()

            try:
                quantity = float(quantity_text)

            except ValueError:
                print(f"Invalid quantity: {quantity_text}")
                return

            if quantity <= 0:
                print("Ingredient quantities must be greater than zero.")
                return

            ingredients.append({
                "name": ingredient_name.strip(),
                "quantity": quantity,
                "unit": unit.strip()
            })

        # VALIDATE INGREDIENTS

        if not ingredients:
            print("Please enter at least one ingredient.")
            return

        # FIND CATEGORY IDS

        categories = get_all_categories()

        category_ids = []

        for category_name in category_names:

            category_id = None

            for category in categories:

                if category[1] == category_name:
                    category_id = category[0]
                    break

            if category_id is None:
                print(f"Category not found: {category_name}")
                return

            category_ids.append(category_id)

        # SAVE OR UPDATE RECIPE

        if self.recipe_id is None:

            add_recipe(
                name=recipe_name,
                instruction=instruction,
                category_ids=category_ids,
                ingredients=ingredients
            )

            print("New Recipe Saved")

        else:

            update_recipe(
                recipe_id=self.recipe_id,
                name=recipe_name,
                instruction=instruction,
                category_ids=category_ids,
                ingredients=ingredients
            )

            print("Recipe Edits Saved")

        # REFRESH CATEGORIES

        self.app.categories = get_all_categories()

        # RESET FORM

        self.reset_form()

        # RETURN TO RECIPE LIST

        self.app.open_category_results("All Categories")


    def reset_form(self):

        self.name_input.text = ""
        self.instruction_input.text = ""
        self.ingredients_input.text = ""

        self.category_spinner.clear_selection()

        self.selected_photo_path = None
        self.recipe_id = None

        self.header.text = "New Recipe"

        self.message_label.text = ""

    def open_edit_screen(self, recipe_id):

        self.recipe_id = recipe_id

        self.header.text = "Edit Recipe"

        # RETRIEVE EXISTING RECIPE

        recipe = get_recipe(recipe_id)

        self.name_input.text = recipe["name"]

        # POPULATE CATEGORIES

        self.category_spinner.selected_values = recipe.get(
            "categories",
            []
        )

        self.category_spinner.update_dropdown()

        # POPULATE INGREDIENTS

        ingredients = recipe.get("ingredients", [])

        ingredient_lines = []

        for ingredient in ingredients:

            ingredient_name = ingredient["name"]
            quantity = ingredient["quantity"]
            unit = ingredient["unit"]

            ingredient_lines.append(
                f"{quantity:g}{unit} {ingredient_name}"
            )

        self.ingredients_input.text = "\n".join(ingredient_lines)

        # POPULATE INSTRUCTIONS

        self.instruction_input.text = recipe["instruction"]

        self.form_popup.open()


    def update_category_options(self, instance, meal_type_name):

        # Clear previous category selections
        self.category_spinner.clear_selection()

        # Get categories belonging to selected meal type
        categories = get_categories_by_meal_type(meal_type_name=meal_type_name)

        # Update category dropdown options
        self.category_spinner.values = [
            category[1]
            for category in categories
        ]