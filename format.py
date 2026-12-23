name = 'John'
surname = 'Doe'
age = 25

print('My name is {} {} '.format(name, surname))
# Positional indices specify the order of the arguments: {1} refers to surname
# and {0} refers to name. This prints "My name is Doe John".
print('My name is {1} {0} '.format(name, surname))
print('My name is {s} {n} '.format(n=name, s=surname))
print("My name is {} {} and I am {} years old.".format(name, surname, age))
# The same argument can be passed more than once, even if the result is unusual.
print("My name is {} {} and I am {} years old.".format(name, name, name))

result = 200 / 700
# Formats the result with four significant digits: "the result is 0.2857".
print('the result is {r:1.4}'.format(r=result))

# An f-string inserts variable values directly into the string.
print(f"My name is {name} {surname} and I am {age} years old.")
