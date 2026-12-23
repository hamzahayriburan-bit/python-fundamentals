name = "John"  # Indexing starts at 0: "J" is at index 0.
surname = "Doe"  # Negative indices count from the end: "e" is at -1.
age = 36

greeting = "My name and surname is " + name + " " + surname + " and \nI am " + str(age) + " years old."
length = len(greeting)  # Calculates the length of the string.


# print(greeting)
# print(greeting[0])  # Prints the character at index 0.
# print(greeting[1])  # Prints the character at index 1.
# print(greeting[3])  # Prints the character at index 3.
# print(len(greeting))  # Prints the length of the string.
# print(greeting[length-1])  # Prints the last character of the string.
# print(greeting[-1])  # Prints the last character, just like greeting[length-1].
# print(greeting[2:5])  # Prints characters from index 2 up to, but not including, 5.
# print(greeting[3:])  # Prints characters from index 3 to the end.
# print(greeting[:16])  # Prints characters from the beginning up to, but not including, index 16.
# print(greeting[2:40:2])  # Prints every second character from index 2 up to, but not including, 40.
