# Ask for user's age
age = int(input("What is your age? "))

# Ask if they have parental permission
permission = input("Do you have parental permission? (yes/no): ")

# Check conditions
if age >= 18 or (age >= 13 and permission == 'yes'):
    print("You can watch the movie")
else:
    print("You cannot watch the movie")
