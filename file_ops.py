import subprocess

result = subprocess.run(["/usr/bin/date", "+%F_%T"], capture_output=True, text=True)
fullDate = result.stdout.strip()

result = subprocess.run(["/usr/bin/date", "+%d-%m-%Y_%H-%M-%S"], capture_output=True, text=True)
fileName = result.stdout.strip() + ".txt"

with open(f"{fileName}", "w", encoding="utf-8") as file:
    file.write(f"Line 1 : {fullDate}\n")
    file.write(f"Line 2 : {fileName}\n")
    print(f"{fileName} created. Execute the following cmmand to see contents : \n\ncat {fileName}")
