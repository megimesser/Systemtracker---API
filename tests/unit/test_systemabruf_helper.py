import json
from Systemtracker.helper import df,host,free,uptime,docker_ps,temp,journal,process_mem,process_cpu
from pathlib import Path
import pytest

DATEN = Path(__file__).parent.parent / "data"


# Test df - helperfunction
def test_df_parser(read_in,data_delivery):
    #read_in("df_beispiel.txt")
    #lines = (DATEN / "df_beispiel.txt").read_text().splitlines()  # Arrange: feste Eingabe

    lines = read_in("df_beispiel.txt")
    teststring = lines[0].lower()
    strippart = teststring[0:10]
    print(f" Dies ist der strippart: {strippart}")
    
    
    daten = data_delivery("df_json",df,lines)

    strippart_2 = list(daten[0])[0]
    strippart_2 = str(strippart_2)
    print(f" Dies ist der strippart_2: {strippart_2}")
    print("test strippart_2")


    assert strippart == strippart_2    # Assert: du kennst die Datei, also weißt du exakt, was rauskommen muss





"""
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

"""


# Test df - helperfunction
def test_df_parser_full(read_in,data_delivery):
    lines = read_in("df_beispiel.txt")

    teststring = lines[1].lower()
    #strippart = teststring[0:10]
    #print(strippart)

    f = teststring.split(" ")
    #print(f)

    bereinigt = list(filter(str.strip, f))
    #print(bereinigt)
    
    daten = data_delivery("df_json",df,lines)

   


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
def test_host_parser(read_in,data_delivery):
    lines = read_in("host_beispiel.txt")

    teststring = lines[0].lower()
    strippart = teststring[0:8]
    #print(strippart)
    
    daten = data_delivery("host.json",host,lines)

    strippart_2 = list(daten[0])[0]
    strippart_2 = str(strippart_2)


    assert strippart == strippart_2    # Assert: du kennst die Datei, also weißt du exakt, was rauskommen muss





def test_free_parser(read_in,data_delivery):
    lines = read_in("free_beispiel.txt")

    teststring = lines[1].lower()
    
    f = teststring.split(" ")
    #print(f)

    bereinigt = list(filter(str.strip, f))
    #print(bereinigt)

    daten = data_delivery("free.json",free,lines)

    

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
  





def test_uptime_parser(read_in,data_delivery):
    lines = read_in("uptime_beispiel.txt")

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

    daten = data_delivery("uptime.json",uptime,lines)

    


    data_1 = daten[0]["uptime"].lower()
    data_2 = daten[0]["users"].lower()
    data_3 = daten[0]["load_averages"].lower()
    


    #print(data_6)
    #print(bereinigt[8])

    assert data_1 == bereinigt_1   # Assert: du kennst die Datei, also weißt du exakt, was rauskommen muss
    assert data_2 == bereinigt_2
    assert data_3 == bereinigt_3
 


def test_docker_parser(read_in,data_delivery):
    lines = read_in("docker_beispiel.txt")

    for line in lines: 
        data = json.loads(line)
        

        image = data["Image"]
        container = data["Names"]
        runtime = data["RunningFor"]
        status = data["Status"]
        ports = data["Ports"]
        #print(image,container,runtime,status,ports)

    container = str(container)


    daten = data_delivery("docker.json",docker_ps,lines)
    
    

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


def test_temp_parser(read_in,data_delivery):
    lines = read_in("temp_beispiel.txt")
    teststring = lines[0]


    daten = data_delivery("temp.json",temp,lines)

    
    
    


    daten_1 = daten[0]["temp"]
    #print(daten_1)
    #print(teststring)

    assert daten_1 == teststring



    
def test_journal_parser(read_in,data_delivery):
    lines = read_in("journal_beispiel.txt")

    

    #print(lines)

    daten = data_delivery("journal.json",journal,lines)

    

    daten_1 = daten[0]
    #print(daten_1)
    #print(lines[0])

    assert daten_1 == lines[0]

   # print(daten)


   
#print(dict(lines))





def test_mem_parser(read_in,data_delivery):
    lines = read_in("mem_beispiel.txt")

    for line in lines[1:]:
        
        line = line.split()
        #print(line)
        USER  = line[0]
        PID = line[1]
        MEM = line[3]
    


    #print(lines)

    daten = data_delivery("mem.json",process_mem,lines)


    print(daten)

    daten_1 = daten[0]["User"]
    daten_2 = daten[0]["PID"]
    daten_3 = daten[0]["%MEM"]

    assert daten_1 == USER
    assert daten_2 == PID
    assert daten_3 == MEM



  

def test_cpu_parser(read_in,data_delivery):
    lines = read_in("cpu_beispiel.txt")

    for line in lines[1:]:
        
        line = line.split()
        #print(line)
        USER = line[0]
        PID = line[1]
        CPU = line[2]
    


    #print(lines)

    daten = data_delivery("cpu.json",process_cpu,lines)

    
    print(daten)

    daten_1 = daten[0]["User"]
    daten_2 = daten[0]["PID"]
    daten_3 = daten[0]["%CPU"]

    assert daten_1 == USER
    assert daten_2 == PID
    assert daten_3 == CPU




"""

Parametisierung

import pytest

@pytest.mark.parametrize("eingabe, erwartet", [
    ("45.2 a", "45.2"),
    ("47.0 b", "47.0"),
    ("  50.1 c", "50.1"),
])
def test_erster_wert(eingabe, erwartet):
    assert eingabe.split()[0] == erwartet
"""




@pytest.mark.parametrize("parser, textfile, erwartet", [
    pytest.param(
        process_cpu,
        "cpu_beispiel.txt",
        {"User": "root", "PID": "3", "%CPU": "0.0"},
        id="cpu",
    ),

    pytest.param(
        process_mem,
        "mem_beispiel.txt",
        {"User": "root", "PID": "2", "%MEM": "0.0"},
        id="mem",
    ),


])

def test_parser(read_in, data_delivery, parser, textfile, erwartet):
    lines = read_in(textfile)

    daten = data_delivery("ergebnis.json", parser, lines)

    assert daten[0] == erwartet








    













    


