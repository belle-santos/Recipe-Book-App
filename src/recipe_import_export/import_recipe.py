
import sqlite3

from src.recipe_import_export.recipe_parser import parse_recipe_file


def import_recipe(file_path, connection):

    recipe = parse_recipe_file(file_path)

    cursor = connection.cursor()

    # Categories require a meal type
    if recipe["categories"] and not recipe["meal_type"]:
        raise ValueError("A meal type is required when categories are provided.")

    try:

        with connection:

            # Get or create cuisine
            cuisine_id = None

            if recipe["cuisine"]:

                cursor.execute(
                    """
                    INSERT OR IGNORE INTO cuisines (cuisine_name)
                    VALUES (?)
                    """,
                    (recipe["cuisine"],)
                )

                cursor.execute(
                    """
                    SELECT cuisine_id
                    FROM cuisines
                    WHERE cuisine_name = ?
                    """,
                    (recipe["cuisine"],)
                )

                cuisine_id = cursor.fetchone()[0]

            # Add recipe
            cursor.execute(
                """
                INSERT INTO recipes (
                    recipe_name,
                    instruction,
                    cuisine_id
                )
                VALUES (?, ?, ?)
                """,
                (
                    recipe["recipe_name"],
                    recipe["instruction"],
                    cuisine_id
                )
            )

            recipe_id = cursor.lastrowid

            # Get or create meal type
            meal_type_id = None

            if recipe["meal_type"]:

                cursor.execute(
                    """
                    INSERT OR IGNORE INTO meal_types (meal_type_name)
                    VALUES (?)
                    """,
                    (recipe["meal_type"],)
                )

                cursor.execute(
                    """
                    SELECT meal_type_id
                    FROM meal_types
                    WHERE meal_type_name = ?
                    """,
                    (recipe["meal_type"],)
                )

                meal_type_id = cursor.fetchone()[0]

            # Add recipe categories
            for category_name in recipe["categories"]:

                # Get or create category
                cursor.execute(
                    """
                    INSERT OR IGNORE INTO categories (
                        category_name,
                        meal_type_id
                    )
                    VALUES (?, ?)
                    """,
                    (category_name, meal_type_id)
                )

                cursor.execute(
                    """
                    SELECT category_id
                    FROM categories
                    WHERE category_name = ?
                    AND meal_type_id = ?
                    """,
                    (category_name, meal_type_id)
                )

                category_id = cursor.fetchone()[0]

                # Link recipe and category
                cursor.execute(
                    """
                    INSERT OR IGNORE INTO recipe_categories (
                        recipe_id,
                        category_id
                    )
                    VALUES (?, ?)
                    """,
                    (recipe_id, category_id)
                )

            # Add recipe ingredients
            for ingredient in recipe["ingredients"]:

                ingredient_name = ingredient["ingredient_name"]

                # Get or create ingredient
                cursor.execute(
                    """
                    INSERT OR IGNORE INTO ingredients (ingredient_name)
                    VALUES (?)
                    """,
                    (ingredient_name,)
                )

                cursor.execute(
                    """
                    SELECT ingredient_id
                    FROM ingredients
                    WHERE ingredient_name = ?
                    """,
                    (ingredient_name,)
                )

                ingredient_id = cursor.fetchone()[0]

                # Link ingredient to recipe
                cursor.execute(
                    """
                    INSERT INTO recipe_ingredients (
                        recipe_id,
                        ingredient_id,
                        quantity,
                        unit,
                        preparation
                    )
                    VALUES (?, ?, ?, ?, ?)
                    """,
                    (
                        recipe_id,
                        ingredient_id,
                        ingredient["quantity"],
                        ingredient["unit"],
                        ingredient["preparation"]
                    )
                )

        return recipe_id

    finally:
        cursor.close()

if __name__ == "__main__":

    from pathlib import Path

    from src.database.connection import get_connection
    from src.recipe_import_export.import_recipe import import_recipe


    PROJECT_ROOT = Path(__file__).resolve().parents[2]

    recipe_file = PROJECT_ROOT / "docs" / "pandesal.txt"

    connection = get_connection()

    try:

        recipe_id = import_recipe(recipe_file, connection)

        print(f"Recipe imported successfully! ID: {recipe_id}")

    finally:
        connection.close()