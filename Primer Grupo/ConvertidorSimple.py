kilometro = 12.25 
milla = 7.38

milla_a_kilometro = milla * 1.61
kilometro_a_milla = kilometro / 1.61

print(milla, "Millas son", round(milla_a_kilometro,2), "kilometros")
print(kilometro, "Kilometros son", round(kilometro_a_milla,2), "millas") 

#Otra manera
print("\n")
KM = 1.61

print(milla, "Millas son", round(milla * KM, 2), "Kilometros")
print(kilometro, "Kilometros son", round(kilometro / KM, 2), "Millas")