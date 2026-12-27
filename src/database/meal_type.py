from src.database import (
    get_connection,
    initialise_database
)

def add_meal_type(meal_type_name):

    connection = get_connection()
    cursor = connection.cursor()

    meal_type_name = meal_type_name.strip().title()

    # Check if meal_type already exists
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
        # Otherwise create entry
        cursor.execute(
            """
            INSERT INTO meal_types (meal_type_name)
            VALUES (?)
            """,
            (meal_type_name,)
        )

        connection.commit()
        meal_type_id = cursor.lastrowid

    connection.close()

    return meal_type_id

def get_all_meal_types():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        """
        SELECT
            meal_type_id,
            meal_type_name
        FROM meal_types
        ORDER BY meal_type_id
        """
    )

    meal_types = cursor.fetchall()

    connection.close()

    return meal_types

if __name__ == "__main__":

    # Initialise database
    initialise_database()

    meal_type_names = [
        "Mains",
        "Sides & Salads",
        "Schnacks",
        "Drinks",
        "Other"   
    ]

    for meal_type in meal_type_names:
        add_meal_type(meal_type)

    meal_types = get_all_meal_types()

    for meal_type in meal_types:
        print(meal_type)