# Employee Management System 🏢

A menu-driven Employee Management System developed using
Python and MySQL database connectivity.

This project demonstrates CRUD operations, database
connections, exception handling, and transaction management.

## 📌 Project Overview

The Employee Management System helps manage employee
information efficiently through a command-line interface.

Users can add, view, update, and delete employee records
stored in a MySQL database.

## 🚀 Features

- Add new employees
- View all employee records
- Update employee salary and department
- Delete employees using Employee ID
- Handle invalid inputs
- Handle database connection errors
- Commit and rollback transactions
- Close database connections properly

## 🛠️ Technologies Used

- Python 3
- MySQL
- MySQL Connector/Python
- Visual Studio Code
- MySQL Workbench

## 📂 Project Structure

Employee-Management-System/
    EmployeeManagementSystem.py
    README.md

## 🗄️ Database Structure

Database Name: employee_db

Table Name: Employees

| Column | Data Type |
|--------|-----------|
| EmployeeID | INT PRIMARY KEY |
| Name | VARCHAR(100) |
| Department | VARCHAR(100) |
| Salary | DECIMAL(10,2) |
| Email | VARCHAR(100) |

## ⚙️ Installation and Setup

### 1. Install Python

Download Python from:
https://www.python.org/downloads/

### 2. Install MySQL

Install MySQL Server and MySQL Workbench.

### 3. Install MySQL Connector

Run the following command:

    pip install mysql-connector-python

### 4. Create the Database

Execute these queries in MySQL Workbench:

    CREATE DATABASE IF NOT EXISTS employee_db;

    USE employee_db;

    CREATE TABLE IF NOT EXISTS Employees (
        EmployeeID INT PRIMARY KEY,
        Name VARCHAR(100),
        Department VARCHAR(100),
        Salary DECIMAL(10,2),
        Email VARCHAR(100)
    );

### 5. Run the Application

Open a terminal in the project folder.

Execute:

    python EmployeeManagementSystem.py

Enter your MySQL username and password when prompted.

## 💻 Application Menu

    =================================
        EMPLOYEE MANAGEMENT SYSTEM
    =================================

    1. Add Employee
    2. View Employees
    3. Update Employee
    4. Delete Employee
    5. Exit

    Enter Your Choice:

## 📖 CRUD Operations

| Operation | SQL Command |
|-----------|-------------|
| Create | INSERT |
| Read | SELECT |
| Update | UPDATE |
| Delete | DELETE |

## 🔐 Database Security

- MySQL credentials are entered at runtime.
- Password input is hidden using Python's getpass module.
- SQL queries use parameterized statements.
- Database errors are handled using exception handling.

## 🎯 Learning Outcomes

Through this project, I learned:

- Python database connectivity
- MySQL queries
- CRUD operations
- Transaction management
- Error handling
- Working with database cursors
- Building menu-driven applications

## 🔮 Future Improvements

- Graphical User Interface (GUI)
- Employee search functionality
- Employee attendance management
- Login and authentication system
- Employee report generation

## 👨‍💻 Developer

Nikesh

Python Developer | Learning Python and MySQL

## 📜 Conclusion

This project demonstrates how Python applications
interact with MySQL databases to perform employee
management operations.

It provides practical experience with database
connectivity and CRUD functionality.
