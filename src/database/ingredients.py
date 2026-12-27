from src.database import (
    get_connection,
    initialise_database
)

def add_ingredient(ingredient_name):

    connection = get_connection()
    cursor = connection.cursor()

    ingredient_name = ingredient_name.strip().title()

    # Check if ingredient already exists
    cursor.execute(
        """
        SELECT ingredient_id
        FROM ingredients
        WHERE ingredient_name = ?

        """,
        (ingredient_name,)
    )

    ingredient = cursor.fetchone()

    if ingredient:
        ingredient_id = ingredient[0]

    else:
        # Otherwise create entry
        cursor.execute(
            """
            INSERT INTO ingredients (ingredient_name)
            VALUES (?)
            """,
            (ingredient_name,)
        )

        connection.commit()
        ingredient_id = cursor.lastrowid

    connection.close()

    return ingredient_id

def get_all_ingredients():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        """
        SELECT
            ingredient_id,
            ingredient_name
        FROM ingredients
        ORDER BY ingredient_id
        """
    )

    ingredients = cursor.fetchall()

    connection.close()

    return ingredients

if __name__ == "__main__":

    # Initialise database
    initialise_database()

    ingredients = get_all_ingredients()

    for ingredient in ingredients:
        print(ingredient)