n = int(input("ingresa un numero: "))

print(f"numeros primos del 1 a {n}: ")

for num in range(2, n + 1):
    primo = True
    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            primo = False
        break
    if primo:
        print(num)