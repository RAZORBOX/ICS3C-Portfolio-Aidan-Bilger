# Step 1: Create a list called 'foods' that stores 5 of your favourite foods.
foods = ["pizza", "tacos", "pasta", "ice cream", "sushi"]

# Step 2: Print the entire list.
print("List of foods:", foods)

# Step 3: Print the FIRST and LAST food using their index numbers.
print("First food:", foods[0])  # First item (index 0)
print("Last food:", foods[4])   # Last item (index 4)

# Step 4: Use len() to find how many foods are in your list.
print("Number of foods:", len(foods))

# Step 5: Use a for loop to print each food on its own line.
print("Foods in the list:")
for food in foods:
    print(food)

# Bonus Challenge:
# - Add one more food to your list using append()
foods.append("burger")

# - Print your list again to see the change.
print("Updated list of foods:", foods)
