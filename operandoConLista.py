miLista = [1,2,4,4,1,2,6,6,7,7]
nuevaLista = []

for numero in miLista :
    if numero not in nuevaLista :
        nuevaLista.append(numero)
miLista = nuevaLista[:]

print("La lista sin numeros repetidos: ")
print(miLista)