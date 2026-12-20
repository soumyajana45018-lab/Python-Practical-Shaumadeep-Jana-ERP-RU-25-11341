# Name: Shaumadeep Jana
# Roll Number: ERP-RU-25-11341
# Unit: 3
# Question Number: 3.2

class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        print(f"{self.emp_id:<8} {self.name:<18} {self.department:<15} "
              f"Rs. {self.calculate_salary():,.2f}")

class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary, hra, da, bonus):
        super().__init__(emp_id, name, department, base_salary)
        self.hra, self.da, self.bonus = hra, da, bonus

    def calculate_salary(self):
        return self.base_salary + self.hra + self.da + self.bonus

class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours_worked):
        super().__init__(emp_id, name, department, 0)
        self.hourly_rate, self.hours_worked = hourly_rate, hours_worked

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked

class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance_factor):
        super().__init__(emp_id, name, department, 0)
        self.stipend, self.attendance_factor = stipend, attendance_factor

    def calculate_salary(self):
        return self.stipend * self.attendance_factor

def main():
    employees = [
        FullTimeEmployee("E101", "Aarav", "IT", 30000, 6000, 3000, 2000),
        PartTimeEmployee("E102", "Riya", "Sales", 500, 60),
        Intern("E103", "Kabir", "HR", 12000, 0.90)
    ]

    print("--- MONTHLY PAYROLL REPORT ---")
    print(f"{'ID':<8} {'Name':<18} {'Department':<15} Salary")
    print("-" * 60)
    total = 0
    for employee in employees:
        employee.display_info()  # Polymorphism: correct subclass method runs.
        total += employee.calculate_salary()
    print("-" * 60)
    print(f"Total monthly expenditure: Rs. {total:,.2f}")

if __name__ == "__main__":
    main()
