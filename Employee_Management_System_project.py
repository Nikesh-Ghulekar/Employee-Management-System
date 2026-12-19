''' Employee Management System'''

import mysql.connector
from decimal import Decimal, InvalidOperation
from getpass import getpass

# Enter MySQL credentials when the program starts
username = input("Enter MySQL username: ")
password = getpass("Enter MySQL password: ")


# Database Connection
def connect_db():
    try:
        return mysql.connector.connect(
            host="localhost",
            port=3306,
            user=username,
            password=password,
            database="employee_db"
        )
    except mysql.connector.Error as error:
        print("Database Connection Error:", error)
        return None


# Add Employee
def add_employee():
    try:
        emp_id = int(input("Enter Employee ID: "))
        name = input("Enter Employee Name: ").strip()
        department = input("Enter Department: ").strip()
        salary = Decimal(input("Enter Salary: ").strip())
        email = input("Enter Email: ").strip()

        if emp_id <= 0 or not name or not department or not email:
            print("Invalid employee details!")
            return

        if not salary.is_finite() or salary < 0:
            print("Salary must be a valid non-negative number!")
            return

        con = connect_db()
        if con is None:
            return

        try:
            cursor = con.cursor()
            try:
                query = """
                INSERT INTO Employees
                (EmployeeID, Name, Department, Salary, Email)
                VALUES (%s, %s, %s, %s, %s)
                """
                cursor.execute(
                    query,
                    (emp_id, name, department, salary, email)
                )
                con.commit()
                print("Employee Added Successfully!")
            finally:
                cursor.close()
        except mysql.connector.Error as error:
            con.rollback()
            print("Error Adding Employee:", error)
        finally:
            con.close()

    except (ValueError, InvalidOperation):
        print("Invalid Employee ID or Salary!")


# View Employees
def view_employees():
    con = connect_db()
    if con is None:
        return

    try:
        cursor = con.cursor()
        try:
            cursor.execute("SELECT * FROM Employees ORDER BY EmployeeID")
            records = cursor.fetchall()

            if not records:
                print("No employees found.")
                return

            print("\n--- Employee Details ---")
            for emp in records:
                print("Employee ID:", emp[0])
                print("Name:", emp[1])
                print("Department:", emp[2])
                print("Salary:", emp[3])
                print("Email:", emp[4])
                print("------------------------")
        finally:
            cursor.close()

    except mysql.connector.Error as error:
        print("Error Fetching Employees:", error)
    finally:
        con.close()


# Update Employee
def update_employee():
    try:
        emp_id = int(input("Enter Employee ID to Update: "))
        department = input("Enter New Department: ").strip()
        salary = Decimal(input("Enter New Salary: ").strip())

        if emp_id <= 0 or not department:
            print("Invalid Employee ID or Department!")
            return

        if not salary.is_finite() or salary < 0:
            print("Invalid Salary!")
            return

    except (ValueError, InvalidOperation):
        print("Invalid Employee ID or Salary!")
        return

    con = connect_db()
    if con is None:
        return

    try:
        cursor = con.cursor()
        try:
            query = """
            UPDATE Employees
            SET Department = %s, Salary = %s
            WHERE EmployeeID = %s
            """
            cursor.execute(query, (department, salary, emp_id))

            if cursor.rowcount == 0:
                con.rollback()
                print("Employee not found or no changes made.")
            else:
                con.commit()
                print("Employee Updated Successfully!")
        finally:
            cursor.close()

    except mysql.connector.Error as error:
        con.rollback()
        print("Error Updating Employee:", error)
    finally:
        con.close()


# Delete Employee
def delete_employee():
    try:
        emp_id = int(input("Enter Employee ID to Delete: "))

        if emp_id <= 0:
            print("Employee ID must be positive!")
            return

    except ValueError:
        print("Invalid Employee ID!")
        return

    con = connect_db()
    if con is None:
        return

    try:
        cursor = con.cursor()
        try:
            query = "DELETE FROM Employees WHERE EmployeeID = %s"
            cursor.execute(query, (emp_id,))

            if cursor.rowcount == 0:
                con.rollback()
                print("Employee Not Found!")
            else:
                con.commit()
                print("Employee Deleted Successfully!")
        finally:
            cursor.close()

    except mysql.connector.Error as error:
        con.rollback()
        print("Error Deleting Employee:", error)
    finally:
        con.close()


# Main Menu
def main():
    while True:
        print("\n================================")
        print("    EMPLOYEE MANAGEMENT SYSTEM   ")
        print("================================")
        print("1. Add Employee")
        print("2. View Employees")
        print("3. Update Employee")
        print("4. Delete Employee")
        print("5. Exit")

        choice = input("Enter Your Choice: ")

        if choice == "1":
            add_employee()

        elif choice == "2":
            view_employees()

        elif choice == "3":
            update_employee()

        elif choice == "4":
            delete_employee()

        elif choice == "5":
            print("Thank You! Program Closed.")
            break

        else:
            print("Invalid Choice! Please Try Again.")


if __name__ == "__main__":
    main()

