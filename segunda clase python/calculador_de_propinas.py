print("inserte el valor de su comida")
valor_comida = int(input(">"))

print("ahora indique su porcentaje de propina que quiere dar")
propina = float(input(">"))

print("finalmente diga en cuantas personas se va a dividir la cuenta")
personas = int(input(">"))

if(propina<0):
    propina=0             

valor_final = (valor_comida + (propina/100)* valor_comida)/personas

print("en total por persona seria:")
print(valor_final)  

if(propina<0):
    propina=0                               