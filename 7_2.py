import pyodbc

conn = pyodbc.connect(
    "DRIVER={ODBC Driver 17 for SQL Server};"
    "SERVER=TSI14-E01-07\\SQLEXPRESS01;"
    "DATABASE=master;"
    "Trusted_Connection=yes;"
    "TrustServerCertificate=yes;",
    autocommit=True
)

cursor = conn.cursor()
cursor.execute("""
IF NOT EXISTS (SELECT name FROM sys.databases WHERE name = 'EmployeeDB')
CREATE DATABASE EmployeeDB
""")
cursor.close()
conn.close()

conn = pyodbc.connect(
    "DRIVER={ODBC Driver 17 for SQL Server};"
    "SERVER=TSI14-E01-07\\SQLEXPRESS01;"
    "DATABASE=EmployeeDB;"
    "Trusted_Connection=yes;"
    "TrustServerCertificate=yes;"
)
cursor = conn.cursor()
cursor.execute("""
IF NOT EXISTS (SELECT * FROM sysobjects WHERE name='Employees' AND xtype='U')
CREATE TABLE Employees (
    id INT IDENTITY(1,1) PRIMARY KEY,
    full_name NVARCHAR(100),
    salary INT,
    years INT
)
""")
conn.commit()

class Employee:
    def __init__(self, full_name, salary, years):
        self.full_name = full_name
        self.salary = salary
        self.years = years

    def increase_salary(self):
        if self.years > 5:
            self.salary = int(self.salary * 1.3)

    def save(self, cursor):
        cursor.execute("""
        INSERT INTO Employees (full_name, salary, years)
        VALUES (?, ?, ?)
        """, (self.full_name, self.salary, self.years))

employees = [
    Employee("Κώστας Παπαδόπουλος", 1500, 4),
    Employee("Άννα Ιωάννου", 2300, 2),
    Employee("Κατερίνα Μάρκου", 4000, 1),
    Employee("Άγγελος Δημητρίου", 800, 10),
    Employee("Χρήστος Νικολάου", 1600, 6),
    Employee("Νίκος Αντωνίου", 3000, 12)
]

for emp in employees:
    emp.increase_salary()
    emp.save(cursor)

conn.commit()

cursor.execute("""
SELECT full_name, salary FROM Employees
WHERE salary = (SELECT MAX(salary) FROM Employees)
""")
max_emp = cursor.fetchone()

cursor.execute("""
SELECT full_name, salary FROM Employees
WHERE salary = (SELECT MIN(salary) FROM Employees)
""")
min_emp = cursor.fetchone()

print("\nΥπάλληλος με ΜΕΓΑΛΥΤΕΡΟ μισθό:")
print(max_emp)

print("\nΥπάλληλος με ΜΙΚΡΟΤΕΡΟ μισθό:")
print(min_emp)

cursor.close()
conn.close()


# import pyodbc

# conn = pyodbc.connect(
#     "DRIVER={ODBC Driver 17 for SQL Server};"
#     "SERVER=TSI14-E01-07\SQLEXPRESS01;"
#     "DATABASE=master;"
#     "Trusted_Connection=yes;"
#     "TrustServerCertificate=yes;"
# )
# cursor = conn.cursor()
# cursor.execute("""
# IF NOT EXISTS (SELECT name FROM sys.databases WHERE name = 'EmployeeDB')
# CREATE DATABASE EmployeeDB
# """)
# conn.commit()
# cursor.close()
# conn.close()

# conn = pyodbc.connect(
#     "DRIVER={ODBC Driver 17 for SQL Server};"
#     "SERVER=TSI14-E01-07\SQLEXPRESS01;"
#     "DATABASE=EmployeeDB;"
#     "Trusted_Connection=yes;"
#     "TrustServerCertificate=yes;"
# )
# cursor = conn.cursor()
# cursor.execute("""
# IF NOT EXISTS (SELECT * FROM sysobjects WHERE name='Employeers' AND xtype='U')
# CREATE TABLE Employeers (
#     id INT IDENTITY(1,1) PRIMARY KEY,
#     Full_name NVARCHAR(100),
#     Salary INT,
#     YearsWorked INT
# )
# """)
# conn.commit()

# class Employee:
#     def __init__(self, full_name, salary, years):
#         self.full_name = full_name
#         self.salary = salary
#         self.years = years

#     def increase_salary(self):
#         if self.years > 5:
#             self.salary = int(self.salary + (self.salary * 0.3))

#     def save(self, cursor):
#         cursor.execute("""
#         INSERT INTO Employees (full_name, salary, years)
#         VALUES (?, ?, ?)
#         """, (self.full_name, self.salary, self.years)
#         )

# employees = [
#     Employee("Κώστας Παπαδόπουλος", 1500, 4),
#     Employee("Άννα Ιωάννου", 2300, 2),
#     Employee("Κατερίνα Μάρκου", 4000, 1),
#     Employee("Άγγελος Δημητρίου", 800, 10),
#     Employee("Χρήστος Νικολάου", 1600, 6),
#     Employee("Νίκος Αντωνίου", 3000, 12)
# ]

# for emp in employees:
#     emp.increase_salary()
#     emp.save(cursor)

# conn.commit()

# cursor.execute("""
# SELECT full_name, salary FROM Employees
# WHERE salary = (SELECT MAX(salary) FROM Employees)
# """)
# max_salary_employee = cursor.fetchone()

# cursor.execute("""
# SELECT full_name, salary FROM Employees
# WHERE salary = (SELECT MIN(salary) FROM Employees)
# """)
# min_salary_employee = cursor.fetchone()

# print("\nΥπάλληλος με ΜΕΓΑΛΥΤΕΡΟ μισθό:")
# print(max_salary_employee)

# print("\nΥπάλληλος με ΜΙΚΡΟΤΕΡΟ μισθό:")
# print(min_salary_employee)

# cursor.close()
# conn.close()

