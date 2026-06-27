import random
import time
import os
# Color codes
RED    = "\033[91m"
GREEN  = "\033[92m"
YELLOW = "\033[93m"
BLUE   = "\033[94m"
PURPLE = "\033[95m"
CYAN   = "\033[96m"
WHITE  = "\033[97m"
BOLD   = "\033[1m"
RESET  = "\033[0m"

def file_manager():
    folder = "/data"
    while True:
        print("\n--- File Manager ---")
        print("Files in", folder + ":")
        files = os.listdir(folder)
        files = [f for f in files if f != "lost+found"]
        if files:
            for f in files:
                print("  -", f)
        else:
            print("  (empty)")
        print("\n1. New file")
        print("2. Read file")
        print("3. Delete file")
        print("4. Back")
        pick = input(">>> ")
        if pick == "1":
            name = input("File name: ")
            text = input("Content: ")
            with open(folder + "/" + name, "w") as f:
                f.write(text)
            print("Saved!")
        elif pick == "2":
            name = input("Which file? ")
            try:
                with open(folder + "/" + name, "r") as f:
                    print("\n" + f.read())
            except FileNotFoundError:
                print("No such file.")
        elif pick == "3":
            name = input("Delete which file? ")
            try:
                os.remove(folder + "/" + name)
                print("Deleted.")
            except FileNotFoundError:
                print("No such file.")
        elif pick == "4":
            break

# Dictionary to store accounts: {username: password}
accounts = {}

def signup():
    print("\n--- Create Account ---")
    new_user = input("Choose a username: ")
    if new_user in accounts:
        print("That username is taken. Try another.")
        return
    new_pass = input("Choose a password: ")
    accounts[new_user] = new_pass
    print("Account created! You can now log in.")

def login():
    print("\n--- Login ---")
    user = input("Username: ")
    pw = input("Password: ")
    if user in accounts and accounts[user] == pw:
        print("Welcome,", user)
        return True
    else:
        print("Wrong username or password.")
        return False

# ---- Start screen: signup or login ----
print("=" * 30)
print("  DOUBLEEN OS")
print("=" * 30)

logged_in = False
while not logged_in:
    print("\n1. Login")
    print("2. Create Account")
    choice = input(">>> ")
    if choice == "1":
        logged_in = login()
    elif choice == "2":
        signup()
    else:
        print("Pick 1 or 2.")

# ---- after login, your menu loop starts here ----
while True:
    print( CYAN + "Welcome to Doubleen os v0.04 colour edition!" + RESET )
    print(time.strftime("%H:%M:%S"))
    print(GREEN + """
    Apps:
    1.Magic 8 ball
    2.About Os
    3.Amazing
    4.Exit  
    5.Notes
         """ + RESET)
    user = input(">>>")
    if user == "1" or user == "Magic 8 Ball":
        print("Welcome to Magic 8 Ball!")
        comp = input("Your Question:")
        responses = [
            "Yes",
            "No",
            "Consentrate and ask again later",
            "My sources say Yes",
            "My sources say No",
            "Very Doubtful",
        ]
        print(random.choice(responses))
    elif user == "About Os" or user == "2":
        print("""
    About Os:
    Doubleen os is a linux based operating system made by Heyan Ahlawat
    This version of Doubleen Os is a Testing Version and is the first  
    version of Doubleen Os. Hope you like my new Os-
    Heyan Ahlawat
      """)
    elif user == "Exit" or user == "4":
        break
    elif user == "3" or user == "Amazing":
        print("Welcome to Amazing! This is an app that you can use when you are bored... ")
        print("Powered by Gamer 64")
        print("""
        1.Random number picker
        2.Dice roller
        3.Adventure land
         """) 
        games = input("Pick your game:")
        if games == "1" or games == "Random Number Picker":
            print("Welcome to Random Number Picker!")
            print("""
        1.Pick from 1 to 5
        2.Pick from 1 to 10
        3.Pick from 1 to 20
        4.Pick from 1 to 50
                """)
            game1 = input(">>>")
            if game1 == "1":
                print(random.randint(1, 5))
            elif game1 == "2":
                print(random.randint(1,10))
            elif game1 == "3":
                print(random.randint(1, 20))
            elif game1 == "4":
                print(random.randint(1, 50))
        if games == "2":
                print("Welcome to Dice Roller!")
                print("You got:", random.randint(1, 6))
    elif user == "6" or user == "Files":
        file_manager()

    elif user == "Notes" or user == "5":
        print("\n---Notes---")
        print("1.New Note")
        print("2.Read Note")
        choice = input("Welcome to Notepad, please choose an option:")
        if choice == "1":
            note = input("Enter your note:")
            file = open("Note.txt", "w")
            file.write(note)
            file.close()
            print(GREEN + "Saved!" + RESET)
        elif choice == "2":
            file = open("Note.txt", "r")
            content = file.read()
            file.close()
            print(content)
    else:
        print(RED + "Invalid command!" + RESET)