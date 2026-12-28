import zipfile, json
import os
packages =[f for f in os.listdir(".") if f.endswith(".dpf")]
if not packages:
	print(" No dpf (doubleen os package files) are found")
	input("Press enter to go back: \n")
	exit()
for number, name in enumerate(packages, start=1):
	print(number, name)
choice = int(input("Pick a package: "))
package = packages[choice-1]
z = zipfile.ZipFile(package)
info = json.loads(z.read("info.json"))
print("App: ", info["name"])
print("Version: ", info["version"])
print("Made by: ", info["author"])
answer = input("Install this app? yes or no: \n")
if answer.lower() == "yes":
    total = sum(f.file_size for f in z.infolist())
    bad = [f for f in z.namelist() if ".." in f or f.startswith("/")]
    if total > 100_000_000 or bad:
        print("This pakage looks unsafe, not installing.")
    else:
        folder = "/mnt/stick/doubleen/apps/" + package.replace(".dpf", "")
        os.system("mount -o remount,rw /mnt/stick")
        z.extractall(folder)
        os.system("mount -o remount,ro /mnt/stick")
        print(info["name"], "installed!")
else:
    print("Cancelled.")
input("Press enter to go back: ")
