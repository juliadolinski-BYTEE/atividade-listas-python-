frutas = ['maçã', 'banana', 'laranja', 'uva', 'melancia']
numeros = [10, 25, 3, 47, 8, 15, 30]

print("Primeiro elemento:", frutas[0])
print("Último elemento sem índice negativo:", frutas[len(frutas) - 1])
print("Último elemento com índice negativo:", frutas[-1])

frutas.append("morango")
frutas.insert(2, "kiwi")

frutas.remove("banana")

print("\nLista de frutas:")
print(frutas)

print("\nNúmeros maiores que 15:")
for numero in numeros:
    if numero > 15:
        print(numero)

print("\nOrdem crescente:")
print(sorted(numeros))

print("\nOrdem decrescente:")
print(sorted(numeros, reverse=True))