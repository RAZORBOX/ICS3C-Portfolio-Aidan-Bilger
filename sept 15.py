# Ask the user for their name
name = input("What is your name? ")

# Print the greeting
print(f"Hello, {name}!")


# Ask the user for two numbers
num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))

# Add the numbers together
result = num1 + num2

# Print the result
print(f"The sum of {num1} and {num2} is {result}.")


# Ask the user for three numbers
num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))
num3 = float(input("Enter the third number: "))

# Calculate the average
average = (num1 + num2 + num3) / 3

# Print the result
print(f"The average of {num1}, {num2}, and {num3} is {average}.")


# Ask the user for the total cost of their order
total_cost = float(input("Enter the total cost of your order: "))

# Calculate 13% tax
tax = total_cost * 0.13

# Calculate the total amount including tax
total_with_tax = total_cost + tax

# Print the total amount including tax
print(f"The total amount including tax is: ${total_with_tax:.2f}")


# Ask the user for the length and width of the rectangle
length = float(input("Enter the length of the rectangle: "))
width = float(input("Enter the width of the rectangle: "))

# Calculate the area
area = length * width

# Print the result in a clear message
print(f"The area of the rectangle is {area}.")




# Ask the user for the total bill amount
total_bill = float(input("Enter the total bill amount at the restaurant: "))

# Ask the user for the tip percentage
tip_percentage = float(input("Enter the tip percentage you want to leave (e.g., 15 for 15%): "))

# Calculate the tip amount
tip_amount = total_bill * (tip_percentage / 100)

# Calculate the total bill including tip
total_with_tip = total_bill + tip_amount

# Print the results clearly
print(f"Tip amount: ${tip_amount:.2f}")
print(f"Total bill including tip: ${total_with_tip:.2f}")

