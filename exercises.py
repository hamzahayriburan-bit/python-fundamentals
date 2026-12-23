age = int(input("Enter your age: "))
name = input("Enter your name: ")

print("Hello " + name + ", you are " + str(age) + " years old.")


number1 = int(input("Enter the first number: "))
number2 = int(input("Enter the second number: "))
total = number1 + number2
difference = number1 - number2
product = number1 * number2
quotient = number1 / number2
print("Sum: " + str(total))
print("Difference: " + str(difference))
print("Product: " + str(product))
print("Quotient: " + str(quotient))


product_price = float(input("Enter the product price: "))
quantity = int(input("Enter the quantity: "))

total_price = product_price * quantity
print("Total price: " + str(total_price))


order1 = float(input("Enter the price of the first order: "))
order2 = float(input("Enter the price of the second order: "))
order3 = float(input("Enter the price of the third order: "))

total_order = order1 + order2 + order3
print("Total order amount: " + str(total_order))
print(type(total_order))
