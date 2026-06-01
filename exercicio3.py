palavras = ['python', 'lista', 'programação', 'código', 'loop', 'função']
numeros = list(range(1, 21))

quadrados = [x ** 2 for x in range(1, 11)]
print("Quadrados de 1 a 10:")
print(quadrados)

pares = [x for x in numeros if x % 2 == 0]
print("\nNúmeros pares:")
print(pares)

comprimentos = [len(palavra) for palavra in palavras]
print("\nComprimento das palavras:")
print(comprimentos)

maiusculas = [palavra.upper() for palavra in palavras if len(palavra) > 5]
print("\nPalavras com mais de 5 letras em maiúsculas:")
print(maiusculas)

tuplas = [(x, x ** 2) for x in range(1, 6)]
print("\nTuplas (número, quadrado):")
print(tuplas)