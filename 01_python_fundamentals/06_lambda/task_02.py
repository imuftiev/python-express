employees = [
    {"name": "Alex", "age": 25, "salary": 3000, "department": "IT"},
    {"name": "John", "age": 30, "salary": 4500, "department": "HR"},
    {"name": "Maria", "age": 22, "salary": 5000, "department": "IT"},
    {"name": "David", "age": 35, "salary": 4000, "department": "Finance"},
    {"name": "Anna", "age": 28, "salary": 3500, "department": "HR"}
]

print("Сортировка списка по зарплате (от большей к меньшей):\n",
      sorted(employees, key=lambda employee: - employee.get("salary", 0)))
print("Сортировка списка по возрасту:\n", sorted(employees, key=lambda employee: employee.get("age", 0)))
print("Сортировка списка по имени (алфавитный порядок):\n",
      sorted(employees, key=lambda employee: employee.get("name", "0")))

print("Сортировка списка по имени (с конца алфавита):\n",
      sorted(employees, key=lambda employee: employee.get("name", "0"))[::-1])
print("Сортировка списка по имени (с конца алфавита):\n",
      sorted(
          employees,
          key=lambda employee: tuple(-ord(char) for char in employee["name"]) + (1,)
      ))

print("Сортировка списка по отделу а внутри каждого отдела по зарплате:\n",
      sorted(employees, key=lambda employee: (employee["department"], employee["salary"])))
print("Сортировка списка по длине имени:\n",
      sorted(employees, key=lambda employee: len(employee.get("name", "0"))))
print("Сортировка списка по отделу а внутри каждого отдела по зарплате:\n",
      sorted(employees, key=lambda employee: (employee["salary"], employee["name"])))
