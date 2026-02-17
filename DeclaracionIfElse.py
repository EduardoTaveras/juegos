# Fundamentos de la declaración if-else

ingreso = float(input("Introduzca el ingreso anual: "))

if ingreso < 85528 :
    impuesto = ingreso * 0.18 - 556.02
else :
   impuesto = (ingreso - 85528) * 0.32 + 14839.02

if impuesto < 0.0 :
    impuesto = 0.0
   
print(f"El impuesto es: {round(impuesto,0)} pesos")
