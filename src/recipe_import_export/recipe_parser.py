
import re
from pathlib import Path


SECTION_HEADERS = {
    "RECIPE NAME",
    "CUISINE",
    "MEAL TYPE",
    "CATEGORIES",
    "INGREDIENTS",
    "INSTRUCTIONS"
}


def parse_recipe_file(file_path):

    file_path = Path(file_path)

    with open(file_path, "r", encoding="utf-8-sig") as recipe_file:
        lines = recipe_file.readlines()

    sections = {}
    current_section = None

    # Separate file into sections
    for line in lines:

        stripped_line = line.strip()

        if stripped_line.upper() in SECTION_HEADERS:
            current_section = stripped_line.upper()
            sections[current_section] = []
            continue

        if current_section is not None:
            sections[current_section].append(line.rstrip())

    # Check required sections
    required_sections = [
        "RECIPE NAME",
        "INGREDIENTS",
        "INSTRUCTIONS"
    ]

    for section in required_sections:
        if not any(line.strip() for line in sections.get(section, [])):
            raise ValueError(f"Missing or empty section: {section}")

    # Recipe name
    recipe_name = " ".join(sections["RECIPE NAME"]).strip()

    # Cuisine
    cuisine = None

    if sections.get("CUISINE"):
        cuisine = " ".join(sections["CUISINE"]).strip() or None

    # Meal type
    meal_type = None

    if sections.get("MEAL TYPE"):
        meal_type = " ".join(sections["MEAL TYPE"]).strip() or None

    # Categories
    categories = []

    if sections.get("CATEGORIES"):

        category_text = " ".join(sections["CATEGORIES"])

        categories = [
            category.strip()
            for category in category_text.split(",")
            if category.strip()
        ]

    # Ingredients
    ingredients = []

    for line in sections["INGREDIENTS"]:

        line = line.strip()

        if not line:
            continue

        # Separate ingredient preparation
        ingredient_parts = line.split(",", 1)

        ingredient_description = ingredient_parts[0].strip()

        preparation = (
            ingredient_parts[1].strip()
            if len(ingredient_parts) > 1
            else None
        )

        # Extract quantity, unit and ingredient name
        match = re.match(
            r"^(\d+(?:\.\d+)?|\d+/\d+)?\s*([a-zA-Z]+)?\s*(.*)$",
            ingredient_description
        )

        if not match:
            raise ValueError(f"Invalid ingredient format: {line}")

        quantity_text, unit, ingredient_name = match.groups()

        quantity = None

        if quantity_text:

            if "/" in quantity_text:
                numerator, denominator = quantity_text.split("/")
                quantity = float(numerator) / float(denominator)
            else:
                quantity = float(quantity_text)

            if quantity <= 0:
                raise ValueError(f"Invalid quantity: {line}")

        if not ingredient_name.strip():
            raise ValueError(f"Missing ingredient name: {line}")

        ingredients.append({
            "ingredient_name": ingredient_name.strip(),
            "quantity": quantity,
            "unit": unit or None,
            "preparation": preparation
        })

    # Instructions - preserve paragraph structure
    instruction = "\n".join(
        line.strip()
        for line in sections["INSTRUCTIONS"]
    ).strip()

    return {
        "recipe_name": recipe_name,
        "instruction": instruction,
        "cuisine": cuisine,
        "meal_type": meal_type,
        "categories": categories,
        "ingredients": ingredients
    }
