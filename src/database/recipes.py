from src.database import (
    get_connection,
    initialise_database,
    add_ingredient
)

def add_recipe(name, instruction, category_id, ingredients, category_type):

    connection = get_connection()
    cursor = connection.cursor()

    try:

        cursor.execute(
            """
            INSERT INTO recipes (name, instruction, category_id, category_type)
            VALUES (?, ?, ?, ?)
            """,
            (name, instruction, category_id, category_type)
        )

        recipe_id = cursor.lastrowid

        for ingredient in ingredients:

            ingredient_id = add_ingredient(cursor, ingredient["name"])

            cursor.execute(
                """
                INSERT INTO recipe_ingredients
                    (recipe_id, ingredient_id, quantity, unit)
                VALUES (?, ?, ?, ?)
                """,
                (
                    recipe_id,
                    ingredient_id,
                    ingredient["quantity"],
                    ingredient["unit"]
                )
            )

        connection.commit()

        return recipe_id

    except Exception:

        connection.rollback()
        raise

    finally:

        connection.close()


def search_recipes(
        keywords=None,
        meal_types=None,
        categories=None,
        cuisines=None,
        ingredients=None
    ):

    connection = get_connection()
    cursor = connection.cursor()

    conditions = []
    query_parameters = []

    # Convert individual values into lists
    def normalise_values(values):

        if values is None:
            return []

        if isinstance(values, str):
            values = [values]

        return [
            value.strip()
            for value in values
            if value.strip()
        ]

    # Keywords: search recipe name and instructions
    keywords = normalise_values(keywords)

    if keywords:

        keyword_conditions = []

        for keyword in keywords:

            keyword_conditions.append(
                """
                (
                    recipe_name LIKE ?
                    OR instruction LIKE ?
                )
                """
            )

            search_term = f"%{keyword}%"

            query_parameters.extend([
                search_term,
                search_term
            ])

        conditions.append(
            "(" + " OR ".join(keyword_conditions) + ")"
        )

    # Meal types
    meal_types = normalise_values(meal_types)

    if meal_types:

        placeholders = ", ".join(["?"] * len(meal_types))

        conditions.append(
            f"""
            EXISTS (
                SELECT 1
                FROM recipe_categories rc
                JOIN categories c
                    ON rc.category_id = c.category_id
                JOIN meal_types mt
                    ON c.meal_type_id = mt.meal_type_id
                WHERE rc.recipe_id = recipes.recipe_id
                AND mt.meal_type_name IN ({placeholders})
            )
            """
        )

        query_parameters.extend(meal_types)

    # Categories
    categories = normalise_values(categories)

    if categories:

        placeholders = ", ".join(["?"] * len(categories))

        conditions.append(
            f"""
            EXISTS (
                SELECT 1
                FROM recipe_categories rc
                JOIN categories c
                    ON rc.category_id = c.category_id
                WHERE rc.recipe_id = recipes.recipe_id
                AND c.category_name IN ({placeholders})
            )
            """
        )

        query_parameters.extend(categories)

    # Cuisines
    cuisines = normalise_values(cuisines)

    if cuisines:

        placeholders = ", ".join(["?"] * len(cuisines))

        conditions.append(
            f"""
            EXISTS (
                SELECT 1
                FROM cuisines cu
                WHERE cu.cuisine_id = recipes.cuisine_id
                AND cu.cuisine_name IN ({placeholders})
            )
            """
        )

        query_parameters.extend(cuisines)

    # Ingredients
    ingredients = normalise_values(ingredients)

    if ingredients:

        placeholders = ", ".join(["?"] * len(ingredients))

        conditions.append(
            f"""
            EXISTS (
                SELECT 1
                FROM recipe_ingredients ri
                JOIN ingredients i
                    ON ri.ingredient_id = i.ingredient_id
                WHERE ri.recipe_id = recipes.recipe_id
                AND i.ingredient_name IN ({placeholders})
            )
            """
        )

        query_parameters.extend(ingredients)

    # Build final query
    query = """
        SELECT
            recipes.recipe_id,
            recipes.recipe_name,
            recipes.instruction,
            recipes.recipe_photo,
            cuisines.cuisine_name

        FROM recipes

        LEFT JOIN cuisines
            ON recipes.cuisine_id = cuisines.cuisine_id
    """

    if conditions:
        query += " WHERE " + " AND ".join(conditions)

    query += " ORDER BY recipes.recipe_name"

    cursor.execute(query, query_parameters)

    recipes = cursor.fetchall()

    connection.close()

    return recipes

if __name__ == "__main__":

    # Initialise database
    initialise_database()
