def agane():
    agan = input("Do you want play agan?  Yes OR On ").lower()
    if agan == "no":
        print("Enter next to skip")
    else:
        while agan == "yes":
            game()
            break
def game():
    print("Welcome to our game")
    print("There are tow boxes here: a Red box and a Green box")
    choice_boxes = input("Which box do you like to open? ").lower()
    if choice_boxes == "red":
        print("You opened box full of crocodiles ")
        print("Sorry! you lose! \n")
        agane()
    elif choice_boxes == "green":
        print("Great! you opened box full of three doors")
        choice_doors= input("which door do you like to open: 1  2 or 3 ")
        if choice_doors == "1":
            print("You opened door full of snakes \n")
            agane()
        elif choice_doors == "2":
            print("You opened door full of spiders \n")
            agane()
        elif choice_doors == "3":
            print("You opened door full of money ")
            print("YOU WIM \n")
            agane()
        else:
            print(f"Sorry! {choice_boxes} is not our choice \n")
            agane()
    else:
        print(f"Sorry! {choice_boxes} is not our choice \n")
        agane()
game()