
print("Bucle for:")
for Jonathan in range(1, 10 + 1):
    if Jonathan % 2 == 0:
        print(Jonathan, "es par")
    else:
        print(Jonathan, "es impar")

print("\nBucle while:")

Jonathan = 1
while Jonathan <= 10:
    if Jonathan == 5:
        print("Jonathan llegó a 5, continuamos")
        Jonathan += 1
        continue
    print("Valor de Jonathan:", Jonathan)
    Jonathan += 1
