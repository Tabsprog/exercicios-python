print(2 + 3 ** 2 * (4 - 1))
print(2 + 9 * 3)
print(2 + 27)
print(17 // 3 + 10 % 4 * 2 - 1 / 2)
print(2 ** 2 ** 3 - 6 / 2)
print((10 + 5) // 4 + 2 * 3)
print(20 % 6 + 2 ** 3 - 5)
print(not False or False and True)
n1 = int(input('Um valor: '))
n2 = int(input('Outro valor: '))
s = n1 + n2
m = n1 * n2
d = n1 / n2
di = n1 // n2
e = n1 ** n2
print('A soma é {}, o produto é {} e a divisão é {}'.format(s, m, d), end=' '  )
print('Divisão inteira {} e potência {}'.format(di, e))
n = int(input('Digite um número inteiro: '))
antecessor = n - 1
sucessor = n + 1

print(f'Analisando o valor {n}, seu antecessor é {antecessor} e o sucessor é {sucessor}.')
n1 = float(input('Primeira nota do aluno: '))
n2 = float(input('Segunda nota do aluno: '))
media = (n1 + n2) / 2

print(f'A média entre {n1:.1f} e {n2:.1f} é igual a {media:.1f}.')
largura = float(input('Largura da parede (m): '))
altura = float(input('Altura da parede (m): '))

area = largura * altura
tinta = area / 2

print(f'A sua parede tem a dimensão de {largura}x{altura} e a sua área é de {area:.2f}m².')
print(f'Para pintar essa parede, você precisará de {tinta:.2f}l de tinta.')