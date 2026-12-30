from src.database import (
    get_connection,
    initialise_database
)

def add_category(category_name, meal_type_name):

    connection = get_connection()
    cursor = connection.cursor()

    category_name = category_name.strip().title()
    meal_type_name = meal_type_name.strip().title()

    # Retrieve meal_type_id
    cursor.execute(
        """
        SELECT meal_type_id
        FROM meal_types
        WHERE meal_type_name = ?

        """,
        (meal_type_name,)
    )

    meal_type = cursor.fetchone()

    if meal_type:
        meal_type_id = meal_type[0]
    else:
        print(f"Meal type '{meal_type_name}' does not exist.")
        connection.close()
        return None
    
    # Check if category already exists with meal type
    cursor.execute(
        """
        SELECT category_id
        FROM categories
        WHERE category_name = ?
        AND meal_type_id = ?

        """,
        (category_name, meal_type_id)
    )

    category = cursor.fetchone()

    if category:
        category_id = category[0]

    # If category doesn't exist, create a new entry
    else:
    
        cursor.execute(
            """
            INSERT INTO categories (category_name, meal_type_id)
            VALUES (?, ?)
            """,
            (category_name, meal_type_id)
        )

        connection.commit()
        category_id = cursor.lastrowid

    connection.close()

    return category_id


def delete_category(category_id):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        """
        SELECT 
            categories.category_name,
            meal_types.meal_type_name
        FROM categories
        LEFT JOIN meal_types
            ON categories.meal_type_id = meal_types.meal_type_id
        WHERE categories.category_id = ?
        """,
        (category_id,)
    )
    category = cursor.fetchone()

    cursor.execute(
        """
        DELETE FROM categories
        WHERE category_id = ?
        """,
        (category_id,)
    )

    connection.commit()
    connection.close()

    if category:
        print(f"Category ID: {category_id} {category} successfully deleted")
    else:
        print(f"Category ID: {category_id} does not exist.")


def get_all_categories():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        """
        SELECT
            category_id,
            category_name,
            meal_type_id
        FROM categories
        ORDER BY category_id
        """
    )

    categories = cursor.fetchall()

    connection.close()

    return categories

def get_categories_by_meal_type(meal_type_id=None, meal_type_name=None):

    connection = get_connection()
    cursor = connection.cursor()

    if meal_type_name:
        meal_type_name = meal_type_name.strip().title()
        cursor.execute(
            """
            SELECT
                meal_type_id
            FROM meal_types
            WHERE meal_type_name = ?
            
            """,
            (meal_type_name, )
        )
        meal_type = cursor.fetchone()
        meal_type_id = meal_type[0]

    cursor.execute(
        """
        SELECT
            category_id,
            category_name
        FROM categories
        WHERE meal_type_id = ?
        ORDER BY category_id
        """,
        (meal_type_id,)
    )

    categories = cursor.fetchall()

    connection.close()

    return categories

if __name__ == "__main__":

    # Initialise database
    initialise_database()

    category_names = [
        ("Quick & Easy", "Mains"),
        ("One Pan/Tray", "Mains"),
        ("Slow Cooker", "Mains"),
        ("Vegetarian", "Mains"),
        ("Other", "Mains"),
        ("Breads", "Sides & Salads"),
        ("Potatoes", "Sides & Salads"),
        ("Vegetables", "Sides & Salads"),
        ("Salads", "Sides & Salads"),
        ("Other", "Sides & Salads"),
        ("Cupcakes", "Schnacks"),
        ("Cakes", "Schnacks"),
        ("Cheesecake", "Schnacks"),
        ("Cookies", "Schnacks"),
        ("Loaves", "Schnacks"),
        ("Brownies & Traybakes", "Schnacks"),
        ("Breads", "Schnacks"),
        ("Puto & Suman", "Schnacks"),
        ("Puddings", "Schnacks"),
        ("Pastries", "Schnacks"),
        ("Crumbles", "Schnacks"),
        ("Fillings & Frostings", "Schnacks"),
        ("Other", "Schnacks"),
        ("Mocktails", "Drinks"),
        ("Cocktails", "Drinks"),
        ("Milk-Based", "Drinks"),
        ("Other", "Drinks"),
        ("Other", "Other")

    ]

    for (category, meal_type) in category_names:
        add_category(category, meal_type)

    # delete_category(1)

    categories = get_all_categories()

    for category in categories:
        print(category)