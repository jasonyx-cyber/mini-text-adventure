print("You wake up in a dark forest.")

choice1 = input("Go left or right?").lower()

if choice1 == "left":
    print("YOu see a river.")
    choice2 = input("Swim or build a raft?").lower()
    if choice2 == "swim":
        print("You are eaten by a crocodile.game over.")
    else:
        print("You escape safely across the river.You win!")
elif choice1 == "right":
    print("You find a cave.")
    choice2 = input("Enter or run away?").lower()

    if choice2 == "enter":
        print("You find treasure inside the cave! You win!")
    else:
        print("You run into a bear and get caught. Game over.")

else:
    print("Invalid choice. Game over.")