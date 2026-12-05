from config import DISK_DATA
import json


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