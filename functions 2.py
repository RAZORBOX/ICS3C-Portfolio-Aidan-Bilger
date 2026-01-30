def sub(num1, num2):
    """
    -------------------------------------------------------
    Takes two numbers and subtracts them
    -------------------------------------------------------
    Parameters:
        num1 - first number from user  (int)
        num2 - second number from user (int)
    Returns:
        result - value of the result of num1 and num2 being subtracted (int)
    -------------------------------------------------------
    """
    result = num1 - num2  # Perform the subtraction
    return result  # Return the result

# Example usage with user input
num1 = int(input("Enter the first number: "))  # Get first number from user
num2 = int(input("Enter the second number: "))  # Get second number from user
result = sub(num1, num2)  # Call the function with user inputs
print(f"The result of subtracting {num2} from {num1} is: {result}")  # Print the result
