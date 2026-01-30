# Get user input for the starting number and the step size
start_number = int(input("Enter a number to count from: "))
step_size = int(input("Enter how much to count by each time (must be positive): "))

# Ensure step_size is positive
if step_size <= 0:
    print("Step size must be a positive integer.")
else:
    # Perform the countdown using a for loop
    for number in range(start_number, -1, -step_size):  # Changed to -1 to include 0
        print(number)

    # Print "Blast off!" after the countdown
    print("Blast off!")
