
from database import get_db_connection


def get_all_students(search=""):

    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    try:
        query = """
            SELECT * FROM students
            WHERE name LIKE %s
               OR email LIKE %s
               OR department LIKE %s
            ORDER BY id DESC
        """

        keyword = f"%{search}%"

        cursor.execute(query, (keyword, keyword, keyword))

        return cursor.fetchall()

    finally:
        cursor.close()
        connection.close()


def get_student_by_id(student_id):

    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    try:
        cursor.execute(
            "SELECT * FROM students WHERE id = %s",
            (student_id,)
        )

        return cursor.fetchone()

    finally:
        cursor.close()
        connection.close()


def add_student(name, email, department, study_year):

    connection = get_db_connection()
    cursor = connection.cursor()

    try:
        query = """
            INSERT INTO students
            (name, email, department, study_year)
            VALUES (%s, %s, %s, %s)
        """

        cursor.execute(
            query,
            (name, email, department, study_year)
        )

        connection.commit()

    finally:
        cursor.close()
        connection.close()


def update_student(student_id, name, email, department, study_year):

    connection = get_db_connection()
    cursor = connection.cursor()

    try:
        query = """
            UPDATE students
            SET name = %s,
                email = %s,
                department = %s,
                study_year = %s
            WHERE id = %s
        """

        cursor.execute(
            query,
            (name, email, department, study_year, student_id)
        )

        connection.commit()

    finally:
        cursor.close()
        connection.close()


def delete_student(student_id):

    connection = get_db_connection()
    cursor = connection.cursor()

    try:
        cursor.execute(
            "DELETE FROM students WHERE id = %s",
            (student_id,)
        )

        connection.commit()

    finally:
        cursor.close()
        connection.close()


def count_students():

    connection = get_db_connection()
    cursor = connection.cursor()

    try:
        cursor.execute("SELECT COUNT(*) FROM students")

        return cursor.fetchone()[0]

    finally:
        cursor.close()
        connection.close()
