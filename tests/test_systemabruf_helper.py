import json
from Systemtracker.helper import df,host,free,uptime,docker_ps,temp,journal,process_mem,process_cpu
from pathlib import Path

DATEN = Path(__file__).parent / "data"



# Test df - helperfunction
def test_df_parser(tmp_path):
    lines = (DATEN / "df_beispiel.txt").read_text().splitlines()  # Arrange: feste Eingabe

    teststring = lines[0].lower()
    strippart = teststring[0:10]
    #print(strippart)
    
    ziel = tmp_path / "df.json"

    df(lines, ziel)                        

    daten = json.loads(ziel.read_text())

    strippart_2 = list(daten[0])[0]
    strippart_2 = str(strippart_2)


    assert strippart == strippart_2    # Assert: du kennst die Datei, also weißt du exakt, was rauskommen muss




# Test df - helperfunction
def test_df_parser_full(tmp_path):
    lines = (DATEN / "df_beispiel.txt").read_text().splitlines()  # Arrange: feste Eingabe

    teststring = lines[1].lower()
    #strippart = teststring[0:10]
    #print(strippart)

    f = teststring.split(" ")
    #print(f)

    bereinigt = list(filter(str.strip, f))
    #print(bereinigt)
    
    ziel = tmp_path / "df.json"

    df(lines, ziel)                        


    daten = json.loads(ziel.read_text())


    data_1 = daten[0]["filesystem"].lower()
    data_2 = daten[0]["size"].lower()
    data_3 = daten[0]["used"].lower()
    data_4 = daten[0]["available"].lower()
    data_5 = daten[0]["capacity"].lower()
    data_6 = daten[0]["mounted_on"].lower()

    #print(data_6)
    #print(bereinigt[8])

    assert data_1 == bereinigt[0]    # Assert: du kennst die Datei, also weißt du exakt, was rauskommen muss
    assert data_2 == bereinigt[1]
    assert data_3 == bereinigt[2]
    assert data_4 == bereinigt[3]
    assert data_5 == bereinigt[4]
    assert data_6 == bereinigt[8]




# Test host - helperfunction
def test_host_parser(tmp_path):
    lines = (DATEN / "host_beispiel.txt").read_text().splitlines()  # Arrange: feste Eingabe

    teststring = lines[0].lower()
    strippart = teststring[0:8]
    #print(strippart)
    
    ziel = tmp_path / "host.json"

    host(lines, ziel)                        

    daten = json.loads(ziel.read_text())

    strippart_2 = list(daten[0])[0]
    strippart_2 = str(strippart_2)


    assert strippart == strippart_2    # Assert: du kennst die Datei, also weißt du exakt, was rauskommen muss





def test_free_parser(tmp_path):
    lines = (DATEN/ "free_beispiel.txt").read_text().splitlines()

    teststring = lines[1].lower()
    
    f = teststring.split(" ")
    #print(f)

    bereinigt = list(filter(str.strip, f))
    #print(bereinigt)

    ziel = tmp_path / "free.json"

    free(lines, ziel)                        


    daten = json.loads(ziel.read_text())


    data_1 = daten[0]["marker"].lower()
    data_2 = daten[0]["total"].lower()
    data_3 = daten[0]["used"].lower()
    data_4 = daten[0]["free"].lower()
    data_5 = daten[0]["available"].lower()


    #print(data_6)
    #print(bereinigt[8])

    assert data_1 == bereinigt[0]    # Assert: du kennst die Datei, also weißt du exakt, was rauskommen muss
    assert data_2 == bereinigt[1]
    assert data_3 == bereinigt[2]
    assert data_4 == bereinigt[3]
    assert data_5 == bereinigt[-1]
  





def test_uptime_parser(tmp_path):
    lines = (DATEN/ "uptime_beispiel.txt").read_text().splitlines()

    teststring = lines[0].lower()
    #print(teststring)

    #print(teststring)
    
    f = teststring.split(",")
    #print(f)

    bereinigt_1 = f[0] +f[1]
    bereinigt_2 = f[2]
    bereinigt_3 = f[3]

    #bereinigt = list(filter(str.strip, f))
    #print(bereinigt)
    #print(bereinigt[1] + bereinigt[2])

    ziel = tmp_path / "free.json"

    uptime(lines, ziel)                        


    daten = json.loads(ziel.read_text())


    data_1 = daten[0]["uptime"].lower()
    data_2 = daten[0]["users"].lower()
    data_3 = daten[0]["load_averages"].lower()
    


    #print(data_6)
    #print(bereinigt[8])

    assert data_1 == bereinigt_1   # Assert: du kennst die Datei, also weißt du exakt, was rauskommen muss
    assert data_2 == bereinigt_2
    assert data_3 == bereinigt_3
 


def test_docker_parser(tmp_path):
    lines = (DATEN/ "docker_beispiel.txt").read_text().splitlines()

    for line in lines: 
        data = json.loads(line)
        

        image = data["Image"]
        container = data["Names"]
        runtime = data["RunningFor"]
        status = data["Status"]
        ports = data["Ports"]
        #print(image,container,runtime,status,ports)

    container = str(container)
    
    ziel = tmp_path / "docker.json"


    docker_ps(lines, ziel)                        


    daten = json.loads(ziel.read_text())

    #print(daten)

    data_1 = daten[0]["image"]
    data_2 = daten[0]["container"]
    data_3 = daten[0]["runtime"]
    data_4 = daten[0]["status"]
    data_5 = daten[0]["ports"]
   

    #print(image)
    #print(container)
    #print(runtime)


    assert data_1 == image   # Assert: du kennst die Datei, also weißt du exakt, was rauskommen muss
    assert data_2 == container
    assert data_3 == runtime
    assert data_4 == status
    assert data_5 == ports




    
#print(dict(lines))


def test_temp_parser(tmp_path):
    lines = (DATEN/ "temp_beispiel.txt").read_text().splitlines()

    teststring = lines[0]

    
    
    ziel = tmp_path / "temp.json"


    temp(lines, ziel)                        


    daten = json.loads(ziel.read_text())


    daten_1 = daten[0]["temp"]
    #print(daten_1)
    #print(teststring)

    assert daten_1 == teststring



    
def test_journal_parser(tmp_path):
    lines = (DATEN/ "journal_beispiel.txt").read_text().splitlines()

    

    #print(lines)

    ziel = tmp_path / "journal.json"

    journal(lines,ziel)

    daten = json.loads(ziel.read_text())

    daten_1 = daten[0]
    #print(daten_1)
    #print(lines[0])

    assert daten_1 == lines[0]

   # print(daten)


   
#print(dict(lines))





def test_mem_parser(tmp_path):
    lines = (DATEN/ "mem_beispiel.txt").read_text().splitlines()

    for line in lines[1:]:
        
        line = line.split()
        #print(line)
        USER  = line[0]
        PID = line[1]
        MEM = line[3]
    


    #print(lines)

    ziel = tmp_path / "mem.json"

    process_mem(lines,ziel)

    daten = json.loads(ziel.read_text())
    print(daten)

    daten_1 = daten[0]["User"]
    daten_2 = daten[0]["PID"]
    daten_3 = daten[0]["%MEM"]

    assert daten_1 == USER
    assert daten_2 == PID
    assert daten_3 == MEM



  

def test_cpu_parser(tmp_path):
    lines = (DATEN/ "cpu_beispiel.txt").read_text().splitlines()

    for line in lines[1:]:
        
        line = line.split()
        #print(line)
        USER = line[0]
        PID = line[1]
        CPU = line[2]
    


    #print(lines)

    ziel = tmp_path / "cpu.json"

    process_cpu(lines,ziel)

    daten = json.loads(ziel.read_text())
    print(daten)

    daten_1 = daten[0]["User"]
    daten_2 = daten[0]["PID"]
    daten_3 = daten[0]["%CPU"]

    assert daten_1 == USER
    assert daten_2 == PID
    assert daten_3 == CPU













    













    


