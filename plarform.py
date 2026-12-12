import platform as p
import os

current_os=p.system()
if current_os == 'Windows ':
	os.system("cls")
	print("Script on Windows was executed\n")
elif current_os in ["Linux", "Debian", "Darwin"]:
	os.system("clear")
	print("Script on Linux was executed\n")
else:
	print("Unknown OS\n")

