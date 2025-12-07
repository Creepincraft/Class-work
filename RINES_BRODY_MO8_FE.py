# Initialize empty lists for employee names and salaries
employee_names = []
employee_salaries = []

# Input employee names and salaries using a sentinel value
while True:
    name = input("Enter employee name (or 'done' to finish): ")
    if name.lower() == 'done':
        break
    salary = float(input("Enter employee salary (in even thousands): "))
    
    # Append the entered data to the lists
    employee_names.append(name)
    employee_salaries.append(salary)

# Calculate the average salary
average_salary = sum(employee_salaries) / len(employee_salaries)

# Find and store employees within 5,000 range of the average salary
within_range_employees = []
for i in range(len(employee_names)):
    if abs(employee_salaries[i] - average_salary) <= 5.0:
        within_range_employees.append((employee_names[i], employee_salaries[i]))

# Display the names and salaries of all employees
print("1. Employee Names and Salaries:")
for i in range(len(employee_names)):
    print(f"{employee_names[i]}: {employee_salaries[i]}")

# Display the average of all salaries
print(f"2. Average Salary: {average_salary:.1f}")

# Display employees within 5,000 range of the average
print("3. Employees within 5,000 of Average Salary:")
for name, salary in within_range_employees:
    print(f"{name}: {salary}")
