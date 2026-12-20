# Name: YOUR_NAME
# Roll Number: YOUR_ROLL_NO
# Unit: 3
# Question: 3.2 - University Employee & Payroll System


class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        return f"{self.emp_id:<6}{self.name:<18}{self.department:<14}{self.__class__.__name__:<18}"


class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary, hra_pct=20, da_pct=10, bonus=0):
        super().__init__(emp_id, name, department, base_salary)
        self.hra_pct = hra_pct
        self.da_pct = da_pct
        self.bonus = bonus

    def calculate_salary(self):
        hra = self.base_salary * self.hra_pct / 100
        da = self.base_salary * self.da_pct / 100
        return self.base_salary + hra + da + self.bonus


class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours_worked):
        super().__init__(emp_id, name, department, 0)
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked


class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance_pct):
        super().__init__(emp_id, name, department, stipend)
        self.attendance_pct = attendance_pct

    def calculate_salary(self):
        factor = self.attendance_pct / 100
        if self.attendance_pct < 75:       # penalty for poor attendance
            factor *= 0.8
        return self.base_salary * factor


def payroll_report(staff):
    print("=" * 68)
    print(f"{'MONTHLY PAYROLL REPORT':^68}")
    print("=" * 68)
    print(f"{'ID':<6}{"Name":<18}{"Dept":<14}{'Type':<18}{'Salary':>10}")
    print("-" * 68)
    total = 0
    for emp in staff:                              # polymorphism
        salary = emp.calculate_salary()
        total += salary
        print(emp.display_info() + f"{salary:>10.2f}")
    print("-" * 68)
    print(f"{'TOTAL EXPENDITURE':<56}{total:>12.2f}")
    print("=" * 68)


def main():
    staff = [
        FullTimeEmployee(101, "Dr. Meera Nair", "Computer Sci", 60000, 20, 10, 5000),
        FullTimeEmployee(102, "Prof. R. Sharma", "Mathematics", 55000, 20, 10, 3000),
        PartTimeEmployee(201, "Anil Verma", "Physics", 800, 60),
        PartTimeEmployee(202, "Sunita Rao", "Computer Sci", 900, 45),
        Intern(301, "Rahul Das", "Library", 10000, 90),
        Intern(302, "Priya Singh", "Admin", 12000, 70),
    ]
    payroll_report(staff)


if __name__ == "__main__":
    main()
