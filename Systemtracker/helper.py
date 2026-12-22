import json
import re


def df(lines,path):

    entries = []

    for line in lines[1:]:
        parts = line.split()
        #print(parts)

        entries.append({
            "filesystem": parts[0],
            "size": parts[1],
            "used": parts[2],
            "available": parts[3],
            "capacity": parts[4],
            "mounted_on": parts[-1],
                                        })
    # Für Tests
    #print(entries)

    with open(path, "w") as f:
        json.dump(entries, f, indent=4)
    


def host(lines,path):
    entries = []
    zwischenspeicher = []
    #print(lines)
    for line in lines:

        result = re.sub(r"^.*?:", "", line)
        

        zwischenspeicher.append(result)
    
    entries.append({
            "hostname": zwischenspeicher[0],
            "system": zwischenspeicher[4],
            "kernel": zwischenspeicher[5],
            "architecture": zwischenspeicher[6],
            
                                        })
    
    with open(path, "w") as f:
        json.dump(entries, f, indent=4)
    
    #print(entries)
       


def free(lines,path):
    entries = []
    for line in lines[1:]:
        parts = line.split()

        entries.append({
            "marker": parts[0],
            "total": parts[1],
            "used": parts[2],
            "free": parts[3],
            #"shared": parts[4],
            "available": parts[-1],
                })

    #print(entries)
    with open(path, "w") as f:
        json.dump(entries, f, indent=4)



def uptime(lines,path):
    print(lines)

    entries = []

                
    for line in lines:
        parts = line.split(',')


        #print(parts[1])

        entries.append({
            "uptime": parts[0] + parts[1],
            "users": parts[2],
            "load_averages": parts[3]
                    })

    with open(path, "w") as f:
        json.dump(entries, f, indent=4)

    
def docker_ps(lines,path):
    entries = []
    for line in lines:
        if not line.strip():
            continue
        try:
            data = json.loads(line)
            print(data)
        except json.JSONDecodeError:
            continue
        entries.append({
                "image": data["Image"],
                "container": data["Names"],
                "runtime": data["RunningFor"],
                "status": data["Status"],
                "ports": data["Ports"],
            })

    #print(entries)

    with open(path,"w") as f:
            json.dump(entries, f, indent=4)



def temp(lines, path):
    entries = []

    for line in lines:
        parts = line.split()
        if not parts:          # leere Zeilen überspringen
            continue

        entries.append({
            "temp": parts[0],
        })

    with open(path, "w") as f:
        json.dump(entries, f, indent=4)


        
def journal(lines,path):
    entries = []

    for line in lines:
        #parts = line.split()
        #temp = parts[5:]
        #print(line)
        entries.append(line)
    

    with open(path,"w") as f:
            json.dump(entries,f,indent=4)
    




def process_mem(lines,path):
    entries = []

    for line in lines[1:]:
        line = line.split()
        
        #parts = lines.split()
        #print(line)
        

        entries.append({
            "User" : line[0],
            "PID" : line[1],
            "%MEM" : line[3]
        })
    
    with open(path,"w") as f:
            json.dump(entries,f,indent=4)



def process_cpu(lines,path):
    entries = []

    for line in lines[1:]:
        line = line.split()
        
        #parts = lines.split()
        #print(line)
        #print("pipeline")
        

        entries.append({
            "User" : line[0],
            "PID" : line[1],
            "%CPU" : line[2]
        })
    
    with open(path,"w") as f:
            json.dump(entries,f,indent=4)

