
from database import get_db_connection

def create_user(username, email, password):

    connection = get_db_connection()
    cursor = connection.cursor()

    try:
        query = """
            INSERT INTO users (username, email, password)
            VALUES (%s, %s, %s)
        """

        cursor.execute(query, (username, email, password))
        connection.commit()

        return True

    finally:
        cursor.close()
        connection.close()


def get_user_by_email(email):

    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    try:
        query = "SELECT * FROM users WHERE email = %s"
        cursor.execute(query, (email,))

        return cursor.fetchone()

    finally:
        cursor.close()
        connection.close()
