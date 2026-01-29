# class Car:
#     pass

# car = Car()
# car.model = "Toyota Corolla"
# car.color = "Black"

# print(car.model)
# print(car.color)

# class Rectangle:
#     pass

# rect = Rectangle()
# rect.length = 10
# rect.width = 5

# area = rect.length * rect.width
# perimeter = 2 * (rect.length + rect.width)

# print(area)
# print(perimeter)

# class Student:
#     def __init__(self, name, m1, m2, m3):
#         self.name = name
#         self.m1 = m1
#         self.m2 = m2
#         self.m3 = m3

#     def average(self):
#         avg = (self.m1 + self.m2 + self.m3) / 3
#         print(avg)

# student = Student("Ali", 85, 90, 80)
# student.average()

# class Student:
#     def __init__(self, name, m1, m2, m3):
#         self.name = name
#         self.m1 = m1
#         self.m2 = m2
#         self.m3 = m3

#     def result(self):
#         if self.m1 >= 40 and self.m2 >= 40 and self.m3 >= 40:
#             print("Pass")
#         else:
#             print("Fail")

# student = Student("Ali", 55, 38, 70)
# student.result()

# class Account:
#     def __init__(self, balance, account_number):
#         self.balance = balance
#         self.account_number = account_number

# acc = Account(50000, "AC12345")
# print(acc.balance)
# print(acc.account_number)

# class Account:
#     def __init__(self, balance, account_number):
#         self.balance = balance
#         self.account_number = account_number

#     def debit(self, amount):
#         self.balance -= amount

#     def credit(self, amount):
#         self.balance += amount

#     def print_balance(self):
#         print(self.balance)

# acc = Account(50000, "AC12345")
# acc.debit(5000)
# acc.credit(2000)
# acc.print_balance()
    
# class Employee:
#     def __init__(self, emp_id, name, salary):
#         self.id = emp_id
#         self.name = name
#         self.salary = salary

# emp = Employee(101, "Ali", 60000)
# print(emp.id)
# print(emp.name)
# print(emp.salary)

# class Employee:
#     def __init__(self, emp_id, name, salary):
#         self.id = emp_id
#         self.name = name
#         self.salary = salary

#     def annual_salary(self):
#         print(self.salary * 12)

# emp = Employee(101, "Ali", 60000)
# emp.annual_salary()