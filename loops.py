try:
# Ask the user to input a number
    user_input = int(input("Please enter a number: "))

# Count by 2s starting from 1
    for i in range(1, user_input + 1, 2):
        print(i)
except ValueError:
       user_input = int(input("Please enter a number: "))
for i in range(1, user_input + 1, 2):
    print(i)
