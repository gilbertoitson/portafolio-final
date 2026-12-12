L = int(input("litros cargados"))
V =  25
T = L * V
if L > 50:
    total = T * 0.10
    print("el descuento a sido aplicado")
elif L < 50:
    total = T
    print("el desceunto no aplica")
print("el totla es: ",T)