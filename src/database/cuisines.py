from src.database import (
    get_connection,
    initialise_database
)

def add_cuisine(cuisine_name):

    connection = get_connection()
    cursor = connection.cursor()

    cuisine_name = cuisine_name.strip().title()

    # Check if cuisine already exists
    cursor.execute(
        """
        SELECT cuisine_id
        FROM cuisines
        WHERE cuisine_name = ?

        """,
        (cuisine_name,)
    )

    cuisine = cursor.fetchone()

    if cuisine:
        cuisine_id = cuisine[0]

    else:
        # Otherwise create entry
        cursor.execute(
            """
            INSERT INTO cuisines (cuisine_name)
            VALUES (?)
            """,
            (cuisine_name,)
        )

        connection.commit()
        cuisine_id = cursor.lastrowid

    connection.close()

    return cuisine_id

def get_all_cuisines():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        """
        SELECT
            cuisine_id,
            cuisine_name
        FROM cuisines
        ORDER BY cuisine_name
        """
    )

    cuisines = cursor.fetchall()

    connection.close()

    return cuisines

if __name__ == "__main__":

    # Initialise database
    initialise_database()

    cuisine_names = [
        "Italian",
        "Greek",
        "Latin",
        "Filipino",
        "Australian",
        "Asian",
        "American",
        "French"   
    ]

    for cuisine in cuisine_names:
        add_cuisine(cuisine)

    cuisines = get_all_cuisines()

    for cuisine in cuisines:
        print(cuisine)