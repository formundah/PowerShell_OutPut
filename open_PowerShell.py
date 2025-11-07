import subprocess

# -NoExit is just so powershell doesn't close.
subprocess.Popen(["powershell.exe", "-NoEXit", "-command", "HostName" ])

# then to save the data in a file'
with open("HostNameData.txt", "w") as file:
    subprocess.run(["powershell.exe", "-command", "HostName"], stdout=file, text=True)

# now we can read whats inside of the file.
with open("HostNameData.txt", "r") as file:
    data = file.read()
    print(data)