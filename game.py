import random

# Function to display player stats
def display_stats(player_health):
    print(f"Player Health: {player_health}")

# Combat function
def combat(player_health, monster_health):
    while player_health > 0 and monster_health > 0:
        action = input("Do you want to (1) attack or (2) flee? ")
        if action == "1":
            damage = random.randint(5, 10)  # Random damage
            monster_health -= damage
            print(f"You dealt {damage} damage to the monster!")
        elif action == "2":
            print("You fled the battle!")
            return player_health

        if monster_health > 0:
            damage = random.randint(1, 5)  # Monster attack
            player_health -= damage
            print(f"The monster dealt {damage} damage to you!")

    return player_health

# Main game loop
def main():
    player_health = 100
    inventory = []
    print("Welcome to Dungeon Explorer!")

    while player_health > 0:
        print("\n1. Explore Dungeon\n2. Check Inventory\n3. Quit")
        choice = input("Choose an option: ")
        
        if choice == "1":
            monster_health = random.randint(20, 50)  # Random monster health
            print("You encountered a monster!")
            player_health = combat(player_health, monster_health)
        elif choice == "2":
            print("Inventory:", inventory)
        elif choice == "3":
            print("Thanks for playing!")
            break

        display_stats(player_health)

    if player_health <= 0:
        print("You have died. Game over.")

if __name__ == "__main__":
    main()
