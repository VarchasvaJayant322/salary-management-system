import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password=""
)

cursor = conn.cursor()

cursor.execute("CREATE DATABASE IF NOT EXISTS salary_management")
cursor.execute("USE salary_management")

cursor.execute("SET FOREIGN_KEY_CHECKS = 0")
tables = ["PaymentHistory", "Payslip", "LeaveRequest",
          "SalaryStructure", "Employee", "Job", "Department"]

for t in tables:
    cursor.execute(f"DROP TABLE IF EXISTS {t}")

cursor.execute("SET FOREIGN_KEY_CHECKS = 1")

#Creating Tables

cursor.execute("""
CREATE TABLE Department (
    department_id INT AUTO_INCREMENT PRIMARY KEY,
    department_name VARCHAR(100) NOT NULL UNIQUE,
    manager_id INT NULL
);
""")

cursor.execute("""
CREATE TABLE Job (
    job_id INT AUTO_INCREMENT PRIMARY KEY,
    job_title VARCHAR(100) NOT NULL,
    grade VARCHAR(10),
    min_basic DECIMAL(12,2),
    max_basic DECIMAL(12,2)
);
""")

cursor.execute("""
CREATE TABLE Employee (
    employee_id INT AUTO_INCREMENT PRIMARY KEY,
    first_name VARCHAR(50),
    last_name VARCHAR(50),
    dob DATE,
    gender VARCHAR(10),
    email VARCHAR(100) UNIQUE,
    phone VARCHAR(20),
    hire_date DATE,
    department_id INT,
    job_id INT,
    bank_account_no VARCHAR(50),
    ifsc_code VARCHAR(20),
    FOREIGN KEY (department_id) REFERENCES Department(department_id),
    FOREIGN KEY (job_id) REFERENCES Job(job_id)
);
""")

cursor.execute("""
CREATE TABLE SalaryStructure (
    salary_structure_id INT AUTO_INCREMENT PRIMARY KEY,
    employee_id INT NOT NULL,
    effective_from DATE NOT NULL,
    basic_pay DECIMAL(12,2),
    hra DECIMAL(12,2),
    conveyance DECIMAL(12,2),
    other_allowances DECIMAL(12,2),
    provident_fund_percentage DECIMAL(5,2),
    tax_percentage DECIMAL(5,2),
    other_deductions DECIMAL(12,2),
    FOREIGN KEY (employee_id) REFERENCES Employee(employee_id)
        ON DELETE CASCADE
);
""")

cursor.execute("""
CREATE TABLE Payslip (
    payslip_id INT AUTO_INCREMENT PRIMARY KEY,
    employee_id INT NOT NULL,
    month DATE NOT NULL,
    salary_structure_id INT NOT NULL,
    gross_pay DECIMAL(12,2),
    total_deductions DECIMAL(12,2),
    net_pay DECIMAL(12,2),
    payment_date DATE,
    payment_method VARCHAR(30),
    bank_transaction_id VARCHAR(100),
    FOREIGN KEY (employee_id) REFERENCES Employee(employee_id),
    FOREIGN KEY (salary_structure_id) REFERENCES SalaryStructure(salary_structure_id)
);
""")

cursor.execute("""
CREATE TABLE PaymentHistory (
    payment_id INT AUTO_INCREMENT PRIMARY KEY,
    payslip_id INT NOT NULL,
    employee_id INT NOT NULL,
    payment_amount DECIMAL(12,2),
    payment_date DATE,
    method VARCHAR(30),
    reference_no VARCHAR(100),
    FOREIGN KEY (payslip_id) REFERENCES Payslip(payslip_id),
    FOREIGN KEY (employee_id) REFERENCES Employee(employee_id)
);
""")

# #Inserting Data

cursor.execute("""
INSERT INTO Department (department_name, manager_id)
VALUES ('Finance', NULL), ('HR', NULL), ('Engineering', NULL);
""")

cursor.execute("""
INSERT INTO Job (job_title, grade, min_basic, max_basic)
VALUES
('Software Engineer', 'G3', 30000, 80000),
('Senior Software Engineer', 'G4', 60000, 120000),
('HR Executive', 'G2', 20000, 50000);
""")

cursor.execute("""
INSERT INTO Employee
(first_name, last_name, dob, gender, email, phone, hire_date,
 department_id, job_id, bank_account_no, ifsc_code)
VALUES
('Amit', 'Kumar', '1995-02-10', 'Male', 'amit@example.com', '9876543210',
 '2022-06-01', 3, 1, '1111222233334444', 'IFSC0001'),

('Priya', 'Sharma', '1990-11-05', 'Female', 'priya@example.com', '9876501234',
 '2019-01-15', 1, 3, '4444333322221111', 'IFSC0002');
""")

cursor.execute("""
INSERT INTO SalaryStructure
(employee_id, effective_from, basic_pay, hra, conveyance,
 other_allowances, provident_fund_percentage, tax_percentage, other_deductions)
VALUES
(1, '2025-01-01', 40000, 8000, 2000, 1000, 12, 10, 500),
(2, '2025-01-01', 30000, 6000, 1500, 800, 12, 8, 400);
""")

cursor.execute("""
INSERT INTO Payslip
(employee_id, month, salary_structure_id, gross_pay, total_deductions,
 net_pay, payment_date, payment_method, bank_transaction_id)
VALUES
(1, '2025-01-01', 1, 51000, 6900, 44100, '2025-01-31', 'BankTransfer', 'TXN001'),
(2, '2025-01-01', 2, 38800, 5800, 33000, '2025-01-31', 'BankTransfer', 'TXN002');
""")

cursor.execute("""
INSERT INTO PaymentHistory
(payslip_id, employee_id, payment_amount, payment_date, method, reference_no)
VALUES
(1, 1, 44100, '2025-01-31', 'BankTransfer', 'PAY001'),
(2, 2, 33000, '2025-01-31', 'BankTransfer', 'PAY002');
""")
conn.commit()   
cursor.close()
conn.close()

print("Database, tables, and data created successfully!")