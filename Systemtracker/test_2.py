from config import DISK_DATA, HOST_DATA
import json

"""
with open (DISK_DATA, "r") as file:
    daten = json.load(file)

x = list(daten[0])[0]
print(x)
x = str(x)
x.strip()

with open("df_beispiel.txt") as f:
    lines = f.read().lower()
    

    #print(type(lines))
    f = lines[0:10]
    print(f)
    f = str(f)
    f.strip()

    


print(repr(x))
print(repr(f))


if f == x:
    print("geht")
else: 
    print("fail")

"""


with open(HOST_DATA,"r") as file:
    lines = json.load(file)



splitlines = list(lines[0])[0]
#print(splitlines)

with open("host_beispiel.txt") as file:
    x = file.read()

    x = x[0:8]


#print(x)






with open (DISK_DATA, "r") as file:
    daten = json.load(file)


print(daten[0]["filesystem"])
print(daten[0]["size"])
print(daten[0]["used"])
print(daten[0]["available"])
print(daten[0]["capacity"])
print(daten[0]["mounted_on"])



x = list(daten[0])[0]
x = str(x)
x.strip()

with open("df_beispiel.txt") as f:
    lines = f.read().lower()
    
"""
    #print(type(lines))
    f = lines[0:10]
    print(f)
    f = str(f)
    f.strip()

"""

f = lines.splitlines("\n")
print(f[1])

lines = str(f[1])

result = lines.split(" ")


print(result)

bereinigt = list(filter(str.strip, result))


print(bereinigt)

#print(repr(x))
#print(repr(f))


if bereinigt[0] == daten[0]["filesystem"]:
    print("geht")
else: 
    print("fail")








with open ("docker_beispiel.txt", "r") as file:
    lines = file.read().splitlines()
    #print(lines)
   # print(dict(lines))

for line in lines: 
    data = json.loads(line)
    print(data)



    
#print(dict(lines))


