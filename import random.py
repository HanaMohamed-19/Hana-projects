import random
import time

def first_choice():
    # Handles the initial choice between living room and garden
    # Returns the result (score change) from the chosen location
    print("\nYou see:")
    print("- A dark living room (left)")
    print("- A creepy garden (right)")
    while True:
        choice = input("\nWhich way? (left/right) > ").lower()
        if "left" in choice:
            return living_room()
        elif "right" in choice:
            return garden()
        else:
            print("Please choose left or right")

def living_room():
    # Manages the living room scenario with the dog
    # Returns -10 if player takes jewelry, +5 if backs away
    print("\nYou enter the living room")
    time.sleep(1)
    print("A HUGE dog is guarding some shiny jewelry")
    while True:
        print("\nWhat do you do?")
        print("1) Try to take the jewelry")
        print("2) Back away slowly")
        action = input("> ")
        if action == "1":
            print("\nThe dog attacks Ouch")
            return -10
        elif action == "2":
            print("\nGood call! The dog ignores you.")
            return 5
        else:
            print("Please choose 1 or 2")

def garden():
    # Handles the garden scenario with the mysterious rose
    # Returns +8 if player inspects rose, 0 if leaves
    print("\nThe garden is full of dead plants")
    time.sleep(1)
    print("But one perfect red rose stands out")
    while True:
        print("\nInspect it? (y/n)")
        ans = input("> ").lower()
        if ans == "y":
            print("\nYou find BONES! And hear whispers")
            time.sleep(1.5)
            print(random.choice([
                "Something grabs your ankle",
                "The rose bleeds when you touch it",
                "A ghostly face appears in the dirt"
            ]))
            return 8
        elif ans == "n":
            print("\nYou leave but feel watched")
            return 0
        else:
            print("Please answer y or n")

def ghost_encounter():
    # Manages the ghost encounter event
    # Returns +10 if player fights, -5 if runs
    print("\nGHOST TIME")
    print("\nA spooky ghost appears")
    time.sleep(0.8)
    while True:
        print("\nFight or run?")
        choice = input("> ").lower()
        if "fight" in choice:
            print("\nYou grab a lamp and swing")
            print("Ghost disappears. Phew")
            return 10
        elif "run" in choice:
            print("\nYou trip over a rug Ghost laughs")
            return -5
        else:
            print("Please choose fight or run")

def magic_mirror():
    # Handles the magic mirror interaction
    # Returns +15 if talks to genie, -20 if breaks mirror
    print("\nMAGIC MIRROR")
    print("\nA hand pulls you into the mirror")
    time.sleep(1)
    while True:
        print("\n1) Talk to the genie")
        print("2) Try to break the mirror")
        choice = input("> ")
        if choice == "1":
            print("\nGenie: 'Thanks for being nice'")
            print("You get a magic coin!")
            return 15
        elif choice == "2":
            print("\nThe mirror cracks trapping you inside")
            return -20
        else:
            print("Please choose 1 or 2")

def show_results(score):
    # Displays final results and handles game restart
    print("\n= FINAL RESULTS =")
    print(f"\nYour final score: {score}")
    if score >= 50:
        print("You conquered the mansion Legendary")
    elif score >= 25:
        print("You survived barely")
    elif score >= 0:
        print("You made it out alive barely")
    else:
        print("The mansion consumed your soul")
    
    while True:
        again = input("\nPlay again? (y/n) > ").lower()
        if again == 'y':
            print("\nRestarting")
            time.sleep(1)
            start_game()
            return
        elif again == 'n':
            print("\nGoodbye!")
            return
        else:
            print("Please enter y or n")

def start_game():
    # Main game controller that manages turns and score
    score = 0
    turns = 0
    max_turns = 5
    
    print("\nWelcome to the Haunted Mansion")
    time.sleep(1.2)
    print("\nYour weird uncle left you this creepy old mansion")
    time.sleep(0.8)
    print("The door creaks open. Dust everywhere")
    time.sleep(1)
    
    while turns < max_turns:
        print(f"\n= Turn {turns+1} of {max_turns} =")
        print(f"Current Score: {score}")
        
        score += first_choice()
        print(f"\nScore update: {score}")
        if score <= -30 or score >= 50:
            break
        
        score += ghost_encounter()
        print(f"\nScore update: {score}")
        if score <= -30 or score >= 50:
            break
        
        score += magic_mirror()
        print(f"\nScore update: {score}")
        if score <= -30 or score >= 50:
            break
        
        turns += 1
    
    show_results(score)

if __name__ == "__main__":
    start_game()