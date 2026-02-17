#evalua y encuentra el tiempo final de un periodo de tiempo dado

horas = int(input("Hora de inicio (horas): "))
minutos = int(input("Minuto de inicio (minutos): "))
dura = int(input("Duración del evento (minutos): "))

minutos = minutos + dura
horas = horas + (minutos // 60)

minutos = minutos % 60
horas = horas % 24

print(horas, ":", minutos, sep="")