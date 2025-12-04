# Processar notas de 10 estudantes
# Solicitar 4 notas
# calcular a média
# Exibir o resultado conforme a regra:

soma = 0
média = 0


for i in range(4):
    nota = float(input('Informe a sua nota: '))
    soma += nota
media = soma / 4
print(f'A média foi: {media}')

# for i in range(4):
#     nota = float(input('Informe a sua nota: '))
#     soma += nota
#     print(f'A nota é foi: {i + 1}: {nota}')
# media = soma / 4
# print(f'A média foi: {media}')

if media >= 7:
    print('Aprovado')
elif media >=7 and media <7:
    print('Recuperação')
else:
    print('Reprovado')









