import sqlite3  

DATABASE_URL = "employee_management.db"

def get_db_connection():
    #Establish a connection to the SQLite database
    conn = sqlite3.connect(DATABASE_URL)
    #Enable dictionary-like access for rows
    conn.row_factory = sqlite3.Row
    return conn

def create_employees_table():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS employees (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            first_name TEXT NOT NULL,
            last_name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            position TEXT NOT NULL,
            salary REAL NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    conn.commit()
    conn.close()

if __name__ == "__main__":
    create_employees_table() 
    #Create the employees table if it doesn't exist
    print(f"Database '{DATABASE_URL}' initialized and employees table created.")
