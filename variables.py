# Variables and data types

ali_salary = 5000
ahmet_salary = 4000
tax_rate = 0.27

print(ali_salary - (ali_salary * tax_rate))
print(ahmet_salary - (ahmet_salary * tax_rate))


# Variable naming rules

# Variable names cannot start with a digit.

number1 = 10
print(number1)

number1 = 20
print(number1)

number1 += 30
print(number1)


# Variable names are case-sensitive.
# number1 and Number1 are distinct variables.

age = 20
AGE = 30

print(age)
print(AGE)


# Python supports Unicode identifiers, but using English ASCII names
# is a common convention for readability and collaboration.

person_age = 20
_age = 20


# Data types

x = 1              # int
y = 2.0            # float
name = "Hamza"     # str
is_student = True  # bool


# Multiple variables can be assigned on the same line.

# x, y, name, is_student = (1, 2.0, "Hamza", True)


# The difference between strings and integers

a = "10"
b = "5"

print(a + b)           # "105" -> string concatenation
print(int(a) - int(b))  # 5 -> integer subtraction


# String concatenation

first_name = "Emin"
last_name = "Yılmaz"

print(first_name + " " + last_name)
