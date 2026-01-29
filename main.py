import sys 
from database import create_employees_table
from models import Employee

def print_employee(emp):
    print(f"Employee ID: {emp.id}")
    print(f"First Name: {emp.first_name}")
    print(f"Last Name: {emp.last_name}")
    print(f"Position: {emp.position}")
    print(f"Salary: R{emp.salary:.2f}")
    print(f"Created At: {emp.created_at}")

def create_employee_cli():
    print("\n--- Create New Employee ---")
    try:
        first_name = input("First Name: ").strip()
        last_name = input("Last Name: ").strip()
        email = input("Email: ").strip()
        position = input("Position: ").strip()
        salary = float(input("Salary (R): ").strip())
        

        new_employee = Employee(
            first_name=first_name,
            last_name=last_name,
            email=email,
            position=position,
            salary=salary
        )
        new_employee.save()
        print(f"\nSUCCESS: Employee '{new_employee.first_name} {new_employee.last_name}' created with ID {new_employee.id}.")
    except ValueError as e:
        print(f"\nERROR: {e}")
    except Exception as e:
        print(f"\nERROR: An unexpected error occurred: {e}")

def list_employees_cli():
    print("\n--- All Employees ---")
    employees = Employee.get_all()
    if not employees:
        print("No employees found.")
    for emp in employees:
        print_employee(emp)
        

def get_employee_cli():
    print("\n--- Get Employee by ID ---")
    try:
        emp_id = int(input("Enter Employee ID: ").strip())
        emp = Employee.get_by_id(emp_id)
        if emp:
            print_employee(emp)
        else:
            print(f"ERROR: Employee with ID {emp_id} not found.")
    except ValueError:
        print("ERROR:Invalid ID. Please enter a numeric value.")

def update_employee_cli():
    print("\n--- Update Employee ---")
    emp_id = input("Enter Employee ID to update: ")
    try:
        # Check if employee exists first
        if not Employee.get_by_id(int(emp_id)):
            print(f"ERROR: Employee with ID {emp_id} not found.")
            return

        updates = {}
        print("Enter new values (leave blank to keep current value):")
        first_name = input("First Name: ")
        if first_name: updates['first_name'] = first_name
        last_name = input("Last Name: ")
        if last_name: updates['last_name'] = last_name
        email = input("Email: ")
        if email: updates['email'] = email
        position = input("Position: ")
        if position: updates['position'] = position
        salary_input = input("Salary: ")
        if salary_input: updates['salary'] = float(salary_input)

        if updates:
            Employee.update(int(emp_id), updates)
            print(f"\nSUCCESS: Employee ID {emp_id} updated.")
        else:
            print("No updates provided.")

    except ValueError as e:
        print(f"\nERROR: {e}")

def delete_employee_cli():
    print("\n--- Delete Employee ---")
    employee_id = input("Enter Employee ID to delete: ")
    try:
        Employee.delete(int(employee_id))
        print(f"\nSUCCESS: Employee ID {employee_id} deleted.")
    except ValueError as e:
        print(f"\nERROR: {e}")
    
def main():
    create_employees_table()  # Ensure the employees table exists   
    while True:
        print("\n--- Employee Management CLI ---")
        print("1. Create Employee")
        print("2. List Employees")
        print("3. Get Employee by ID")
        print("4. Update Employee")
        print("5. Delete Employee")
        print("6. Exit")
        choice = input("Select an option (1-6): ").strip()

        if choice == '1':
            create_employee_cli()
        elif choice == '2':
            list_employees_cli()
        elif choice == '3':
            get_employee_cli()
        elif choice == '4':
            update_employee_cli()
        elif choice == '5':
            delete_employee_cli()
        elif choice == '6':
            print("Exiting Employee Management CLI.")
            sys.exit(0)
        else:
            print("Invalid option. Please select a number between 1 and 6.")

if __name__ == "__main__":
    main()