article = input("Article : ")
prix = float(input("Prix : "))
quantite = int(input("Quantite : "))
remise = float(input("Remise en % : "))
Total = prix * quantite 
remise = Total * 10/100 
payer = Total - remise 
print(f"{quantite} * {article}")
print(f"total : { Total :.2f} DH")
print(f"remise : {remise:.2f} DH")
print(f"payer : {payer:.2f} DH")

