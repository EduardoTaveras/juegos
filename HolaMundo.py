i = 2
ii = 1


while True:
    print("\t***** MENU *****\n")
    print("1. Sumar")
    print("2. Rectar")
    print("3. Multiplicar")
    print("4. Dividir")
    print("5. Salir\n")
    user = int(input("Selecciona: "))
    
    if user == 5: 
        break
    elif user == 4:
        print ("Dividir")
    elif user == 3:
        print ("Multiplicar")

