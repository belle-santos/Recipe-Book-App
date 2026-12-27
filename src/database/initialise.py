from src.database import (
    CREATE_TABLES,
    get_connection
)


def initialise_database():

    connection = get_connection()
    cursor = connection.cursor()

    for statement in CREATE_TABLES:
        cursor.execute(statement)

    connection.commit()
    connection.close()
