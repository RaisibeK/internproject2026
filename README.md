# Employee Management CLI

A simple **command-line interface (CLI)** application built with **Python** and **SQLite** to manage employee records.  
This project demonstrates how to design a lightweight CRUD (Create, Read, Update, Delete) system using a database, dataclasses, and modular code organization.


## 📂 Project Structure
employee-management 
1. database.py - Handles database connection and table creation.
2. models.py - Defines the Employee dataclass and CRUD operations.
3. main.py - CLI interface for interacting with the system. 
4. README.md - Project documentation.

## ⚙️ Features

- **Create Employee** - Add a new employee record with validation.
- **List Employees** - View all employees sorted by creation date.
- **Get Employee by ID** - Retrieve details of a specific employee.
- **Update Employee** - Modify employee details (supports partial updates).
- **Delete Employee** - Remove an employee record by ID.
- **Validation** - Ensures proper email format and non-negative salary values.
- **SQLite Database** - Lightweight, file-based persistence (`employee_management.db`).

## 🚀 Getting Started

### 1. Clone the Repository
```bash
git clone https://github.com/RaisibeK/crudproject2026.git


##⚙️ Features

- **Create Employee** - Add a new employee record with validation.
- **List Employees** - View all employees sorted by creation date.
- **Get Employee by ID** - Retrieve details of a specific employee.
- **Update Employee** - Modify employee details (supports partial updates).
- **Delete Employee** - Remove an employee record by ID.
- **Validation** - Ensures proper email format and non-negative salary values.
- **SQLite Database** - Lightweight, file-based persistence ("employee_management.db").

## 🚀 Getting Started

1. Clone the Repository
```bash
git clone https://github.com/your-username/employee-management-cli.git

2. Set Up Environment
- Ensure you have Python 3.8+ installed.
- No external dependencies are required since the project uses Python’s built-in sqlite3 and dataclasses.
- (Optional) Create a virtual environment:
python -m venv venv
venv\Scripts\activate      # On Windows
source venv/bin/activate   # On Linux/Mac

3. Initialize Database
- Run the following to create the employees table:
python database.py
* You should see:
Database 'employee_management.db' initialized and employees table created.

4. Run the CLI
python main.py

🖥️ Usage
Once running, you’ll see the main menu:
--- Employee Management CLI ---
1. Create Employee
2. List Employees
3. Get Employee by ID
4. Update Employee
5. Delete Employee
6. Exit
Select an option (1-6):

#Example Workflow
**Create Employee**
- Enter details (first name, last name, email, position, salary).
- Employee is saved to the database.
**List Employees**
- Displays all employees with their details.
**Update Employee**
- Enter employee ID and update only the fields you want.
**Delete Employee**
- Enter employee ID to remove the record.

🛡️ Validation Rules
- **Email** must contain @.
- **Salary** must be a non-negative number.
- **Unique Email Constraint** - Duplicate emails are not allowed.

📌 **Example Output**
--- Create New Employee ---
First Name: Raisibe
Last Name: Kubyana
Email: kubyana.rc@outlook.com
Position: Developer
Salary (R): 70000

SUCCESS: Employee 'Raisibe Kubyana' created with ID 1.



🛠️ **Future Improvements**
- Add unit tests for CRUD operations.
- Support exporting employee data to CSV/JSON.
- Add search functionality (by name, position).
- Enhance CLI with colored output for better UX.

📄 License
This is an internship assessment project.

👨‍💻 Author
Developed by Raisibe Confidence Kubyana
A simple but practical project to demonstrate Python and SQLite CRUD operations.


