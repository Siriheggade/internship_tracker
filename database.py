import sqlite3

DB_NAME = "application.db"


def get_connection():
    connection = sqlite3.connect(DB_NAME)
    return connection


def initialize_database():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS applications (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            company TEXT NOT NULL,
            role TEXT NOT NULL,
            status TEXT NOT NULL
        )
    """)

    connection.commit()
    connection.close()

def add_application(company, role, status):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO applications (company, role, status)
        VALUES (?, ?, ?)
    """, (company, role, status))

    application_id = cursor.lastrowid

    connection.commit()
    connection.close()

    return application_id

def view_applications():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM applications")
    rows = cursor.fetchall()
    connection.close() 
    return rows

def search_application(company):
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute(
    "SELECT * FROM applications WHERE company = ? COLLATE NOCASE",
    (company,)
    )   
    rows = cursor.fetchall()
    connection.close()
    return rows

def update_application(application_id, status):
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("""
        UPDATE applications
        SET status = ?
        WHERE id = ?
    """,(status,application_id))   
    result = cursor.rowcount > 0
    connection.commit()
    connection.close()
    return result

def delete_application(application_id):
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("""
        DELETE FROM applications WHERE id = ?
    """,(application_id,))   
    result = cursor.rowcount > 0
    connection.commit()
    connection.close()
    return result

def get_statistics():
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute(
    "SELECT status,COUNT(*) FROM applications GROUP BY status"
    )   
    rows = cursor.fetchall()
    statistics = dict(rows)
    connection.close()
    return statistics
    

    

if __name__ == "__main__":
    initialize_database()