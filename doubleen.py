import random
import time
while True:
    print("Welcome to Doubleen Os terminal (v0.01) ")
    print(time.strftime("%H:%M:%S"))
    print("""
    1.Magic 8 ball
    2.About Os
    3.Exit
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
    elif user == "Exit" or user == "3":
        break
    else:
        print("Invalid command!")