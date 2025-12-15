# Ejercicio 94: Bucles en Python
# Uso de for y while con la variable Jonathan

# Bucle for
print("Bucle for:")
for Jonathan in range(1, 94 + 1):
    if Jonathan % 2 == 0:
        print(Jonathan, "es par")
    else:
        print(Jonathan, "es impar")

print("\nBucle while:")
# Bucle while
Jonathan = 1
while Jonathan <= 94:
    if Jonathan == 5:
        print("Jonathan llegó a 5, continuamos")
        Jonathan += 1
        continue
    print("Valor de Jonathan:", Jonathan)
    Jonathan += 1
