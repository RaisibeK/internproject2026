from dataclasses import dataclass
from datetime import datetime
import sqlite3
from database import get_db_connection

@dataclass
class Employee:
    id: int = None
    first_name: str = None
    last_name: str = None
    email: str = None
    position: str = None
    salary: float = None
    created_at: datetime = None

    @staticmethod
    def _validate_fields(data, updating=False):
        required_fields = ['first_name', 'last_name', 'email', 'position', 'salary']
        if not updating:  # only enforce all fields on create
            for field in required_fields:
                if field not in data or data[field] is None:
                    raise ValueError(f"Field '{field}' is required.")
        if 'email' in data and '@' not in data['email']:
            raise ValueError("Invalid email address.")
        if 'salary' in data and (not isinstance(data['salary'], (int, float)) or data['salary'] < 0):
            raise ValueError("Salary must be a non-negative number.")

    def save(self):
        data = self.__dict__
        self._validate_fields(data)
        conn = get_db_connection()
        try:
            cursor = conn.cursor()
            cursor.execute('''
                INSERT INTO employees (first_name, last_name, email, position, salary)
                VALUES (?, ?, ?, ?, ?)
            ''', (self.first_name, self.last_name, self.email, self.position, self.salary))
            conn.commit()
            self.id = cursor.lastrowid
            return self.id
        except sqlite3.IntegrityError:
            raise ValueError(f"Email address '{self.email}' already exists.")
        finally:
            conn.close()
    
    @staticmethod
    def get_all():
        """Fetches all employee records."""
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM employees ORDER BY created_at DESC')
        employees = [Employee(**row) for row in cursor.fetchall()]
        conn.close()
        return employees
    
    @staticmethod
    def get_by_id(employee_id):
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM employees WHERE id = ?', (employee_id,))
        row = cursor.fetchone()
        conn.close()
        if row:
            return Employee(**dict(row))
        return None
    
    @staticmethod
    def update(employee_id, updates):
        Employee._validate_fields(updates, updating=True)
        conn = get_db_connection()
        try:
            set_clause = ', '.join([f"{key} = ?" for key in updates.keys()])
            values = list(updates.values()) 
            values.append(employee_id)
            cursor = conn.cursor()
            cursor.execute(f'''
                UPDATE employees
                SET {set_clause}
                WHERE id = ?
            ''', tuple(values))
            conn.commit()
            if cursor.rowcount == 0:
                raise ValueError(f"Employee with ID {employee_id} does not exist.")
        finally:
            conn.close()

    @staticmethod
    def delete(employee_id):
        conn = get_db_connection()
        try:
            cursor = conn.cursor()
            cursor.execute('DELETE FROM employees WHERE id = ?', (employee_id,))
            conn.commit()
            if cursor.rowcount == 0:
                raise ValueError(f"Employee with ID {employee_id} does not exist.")
        finally:
            conn.close()