#Start code here
import time
import random
import os
import subprocess
def click(page):
  return subprocess.run(["html", "--click", page],
                        stdout=subprocess.PIPE, text=True).stdout.strip()
def fahrenheit_to_celsius(f):
    c = 5 / 9 * (f - 32)
    return c
print("----------Welcome to Doubleen OS----------")
time.sleep(0.5)
while True:
 print("Apps:")
 print("1. Magic 8 Ball")   
 print("2. Mega Calculator")
 print("3. About")
 print("4. Shut Down")
 print("5. Tools")
 print("6. Web")
 print("7. Install")
 User = click("pages/ui.html")
 if User == "1" or User.lower() == "magic 8 ball":
  print("----------Welcome to Magic 8 Ball---------")
  Magic_8_Ball_list = ["It is certain", "It is decidedly so", "Without a doubt", "Yes definitely", "You may rely on it", "As I see it, yes", "Most likely", "Outlook good", "Yes", "Signs to point, yes", "Reply hazy, try again", "Better not tell you now", "Cannot predict now", "Concentrate and try again", "Don't count on it", "My reply is no", "My sources say no", "Outlook not so good", "Very doubtful"]
  user_magic_ball = input("Magic 8 Ball>>> ")
  print(random.choice(Magic_8_Ball_list))
  input("Press Enter to go back")
 elif User == "2" or  User == "Mega Calculator":
    print("----------Welcome to Mega Calculator----------")
    time.sleep(1)
    First_num = int(input("Enter the first number:\n"))
    time.sleep(1)
    Second_num = int(input("Enter the second number:\n"))
    addition =  First_num + Second_num
    subtraction = First_num - Second_num
    multiplication = First_num * Second_num
    division = First_num / Second_num 
    print("----------CALCULATED ANSWERS----------")
    print("Addition answer: ", addition)
    print("Subtraction answer", subtraction)
    print("Multiplication answers", multiplication)
    print("Division answers", division)
    input("Press Enter to go back")
 elif User == "3" or User.lower() == "about":
     subprocess.run(["html", "pages/about.html"])
     input("Press Enter to go back") 
 elif User == "4" or User.lower() == "shut down":
   print(r"""   ______                ____             
  / ____/___  ____  ____/ / /_  __  _____ 
 / / __/ __ \/ __ \/ __  / __ \/ / / / _ \
/ /_/ / /_/ / /_/ / /_/ / /_/ / /_/ /  __/
\____/\____/\____/\__,_/_.___/\__, /\___/ 
                             /____/        """)
   time.sleep(2)
   os.system("poweroff -f")
   break
   break
 elif User == "5" or User.lower() == "tools":
   print("----------Welcome to Tools----------")
   print("1. Fahrenhiet to celsius converter")
   tools = input(">>>")
   if tools == "1" or tools.lower() == "fahrenheit to celsius converter":
    again = "yes"
    while again == "yes":
      temp = float(input("Temperature in Fahrenheit:\n"))
      print("Temperature in Celsius:", fahrenheit_to_celsius(temp))
      again = input("Convert another? yes or no\n")
    print("Goodbye!")
    input("Press Enter to go back")
 elif User == "eggman":
  subprocess.run(["ffmpeg", "-loglevel", "error", "-re", "-i", "videos/eggman.mp4",
                    "-vf", "scale=1920:1200:force_original_aspect_ratio=decrease",
                    "-pix_fmt", "bgra", "-f", "fbdev", "/dev/fb0",
                    "-map", "0:a", "-f", "alsa", "plughw:0,1"])
  input("Press Enter to continue...")
  os.system("clear")
 elif User == "6" or User.lower() == "web":
   subprocess.run(["html", "pages/home.html"])
 elif User == "install":
   subprocess.run(["python3", "installer.py"])