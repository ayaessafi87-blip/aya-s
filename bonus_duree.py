duree = int(input("duree en secondes : "))
heures = duree//3600
reste = duree % 3600
minutes = reste // 60 
secondes = reste % 60
print(heures, "h", minutes, "min" ,secondes, "s")



