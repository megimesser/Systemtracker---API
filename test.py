
name = "TEST   "
zeilen = ["test1", "test_2", "test_3"]

# Passt
def bereinige(name):
    name = name.strip()
    return name.lower()



# Problem könnte hier sein, dass erst ab dem zweiten Array - Element gezählt wird 
#habe es auf 0 gesetzt
def sammle_hosts(zeilen, hosts=[]):
    for zeile in zeilen[1:]:
        teile = zeile.split()
        if not teile:
           continue
        hosts.append(bereinige(teile[0]))
    return hosts

# Hier existiert kein Status als Parameter : wo soll der herkommen ? 
# lefert im default immer unbekannt, weil der Status nie aus dem Systemextrahiert wird
# benötigt eine vorabfrage über den Status des hosts
def baue_bericht(hosts,status):
    bericht = {}
    for host in hosts:
        eintrag = status.get(host, "unbekannt"),
        bericht[host] = eintrag
    return bericht


# Unbekannt steht nicht zur wahl weshalb "offline" immer auf ß stehen wird 
def zaehle_offline(bericht):
    offline = 0
    for host, eintrag in bericht.items():
        eintrag = eintrag[0]
        print(eintrag)
        if eintrag == "offline":
            offline += 1
        else:
            offline = 0
    return offline




if __name__ == "__main__":
    #print(repr(bereinige(name)))
    print(sammle_hosts(zeilen))
    print(sammle_hosts(zeilen, hosts=[]))
    #print(baue_bericht(["a", "b"], {"a": "online", "b": "offline"}))
    #print(zaehle_offline(baue_bericht(["a", "b"], {"a": "online", "b": "offline"})))
   
