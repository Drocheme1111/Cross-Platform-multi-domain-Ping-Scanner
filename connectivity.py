import subprocess
import platform

current_os = platform.system()
if current_os == "Windows":
    param = "-n"
else:
    param = "-c"

#target = input("Enter your Ip address or domain name\n")

domains = open("domain.txt","r")
for target in domains:
    response = subprocess.run(["ping", param, "2", target],stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    if response.returncode == 0:
        print(target ,"is active and alive")
    else:
        print(target, "is inactive or unable to connect")