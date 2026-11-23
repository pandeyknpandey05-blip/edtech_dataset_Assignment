# Question 1: Arithmetic Operations
num1 = 20
num2 = 5
print("Sum:", num1 + num2)
print("Difference:", num1 - num2)
print("Product:", num1 * num2)
print("Quotient:", num1 / num2)
print("Floor Division:", num1 // num2)
print("Modulus:", num1 % num2)
print("Exponent:", num1 ** num2)
# Question 2: List of Fruits

fruits = ["Apple", "Banana", "Orange", "Grapes", "Papaya"]
print("Original List:", fruits)
fruits.append("Mango")

print("After Adding Mango:", fruits)
fruits.remove("Banana")

print("After Removing Banana:", fruits)
fruits.sort()

print("Sorted List:", fruits)
fruits.reverse()

print("Reversed List:", fruits)
# Question 3: Dictionary

student = {
    "Name": "Rahul",
    "Age": 22,
    "Course": "Python"
}

print("Student Details:", student)
print("Student Keys:", student.keys())
print("Student Values:", student.values())
# Question 4: Reusable Functions

def add(a, b):
    return a + b

print("Addition:", add(20, 5))
def subtract(a, b):
    return a - b

print("Subtraction:", subtract(20, 5))
def multiply(a, b):
    return a * b

print("Multiplication:", multiply(20, 5))
def divide(a, b):
    return a / b

print("Division:", divide(20, 5))
# Question 5: Dictionary Operations

employee = {
    "Name": "Amit",
    "Department": "IT",
    "Salary": 50000
}

print("Original Employee Details:", employee)
employee["Experience"] = "2 Years"

print("After Adding Experience:", employee)
employee["Salary"] = 60000

print("After Updating Salary:", employee)
del employee["Department"]

print("After Deleting Department:", employee)
# Question 6: Math Module

import math

print("Square Root:", math.sqrt(144))
print("Factorial:", math.factorial(6))
print("Value of Pi:", math.pi)
# Question 7: Random Password Generator

import random
import string
characters = string.ascii_letters + string.digits
password = ''.join(random.choice(characters) for i in range(8))

print("Generated Password:", password)
# Question 8: User Input and Exception Handling

num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
try:
    result = num1 / num2
    print("Division:", result)

except ZeroDivisionError:
    print("Error: Cannot divide by zero")
# Question 9: Frequency of Elements

data = [2, 3, 4, 2, 5, 2, 3, 6, 5]

frequency = {}

for item in data:
    if item in frequency:
        frequency[item] += 1
    else:
        frequency[item] = 1

print("Frequency:", frequency)
# Question 10: Marks and Grade Calculation

def calculate_result(m1, m2, m3, m4, m5):
    total = m1 + m2 + m3 + m4 + m5
    percentage = total / 5

    if percentage >= 90:
        grade = "A"
    elif percentage >= 75:
        grade = "B"
    elif percentage >= 60:
        grade = "C"
    else:
        grade = "D"

    return total, percentage, grade


result = calculate_result(80, 90, 70, 85, 75)

print("Total Marks:", result[0])
print("Percentage:", result[1])
print("Grade:", result[2])
# Question 11: Employee Salary Analysis

employees = {
    "Amit": 45000,
    "Neha": 55000,
    "Riya": 70000,
    "Raj": 65000
}

print("Original Salaries:", employees)
for name in employees:
    employees[name] = employees[name] * 1.10

print("Updated Salaries:", employees)
highest_paid = max(employees, key=employees.get)

print("Highest Paid Employee:", highest_paid)
print("Highest Salary:", employees[highest_paid])
total_salary = sum(employees.values())
average_salary = total_salary / len(employees)

print("Average Salary:", average_salary)
# Question 12: Student Marks Analysis

students = {
    "Rahul": {"Math": 90, "Science": 88},
    "Aman": {"Math": 78, "Science": 80},
    "Neha": {"Math": 95, "Science": 92}
}

print("Student Details:", students)
for name, marks in students.items():
    total = sum(marks.values())
    average = total / len(marks)

    print(name, "Total Marks:", total)
    print(name, "Average Marks:", average)
top_student = max(
    students,
    key=lambda name: sum(students[name].values())
)

print("Top Scorer:", top_student)
print("Top Score:", sum(students[top_student].values()))
# Question 13: OTP Verification

import random

otp = random.randint(100000, 999999)

print("Generated OTP:", otp)
user_otp = int(input("Enter OTP: "))

if user_otp == otp:
    print("OTP Verification Successful")
else:
    print("Invalid OTP")
# Question 14: Bank Account System

balance = 5000

def deposit(amount):
    global balance
    balance += amount
    print("Deposited:", amount)

def withdraw(amount):
    global balance
    if amount > balance:
        raise ValueError("Insufficient Balance")
    balance -= amount
    print("Withdrawn:", amount)

def check_balance():
    print("Current Balance:", balance)
deposit(1000)
withdraw(500)
check_balance()
try:
    withdraw(10000)
except ValueError as e:
    print("Error:", e)
