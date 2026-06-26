import random
import time
while True:
    print("Welcome to Doubleen Os terminal (v0.01) ")
    print(time.strftime("%H:%M:%S"))
    print("""
    1.Magic 8 ball
    2.About Os
    3.Amazing
    4.Exit
    5.Notes
         """)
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
            print("Saved!")
        elif choice == "2":
            file = open("Note.txt", "r")
            content = file.read()
            file.close()
            print(content)
    else:
        print("Invalid command!")