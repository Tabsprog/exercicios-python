nome = str(input("Digite seu nome completo: ")).strip()

print("Analisando seu nome...")
print(f"Seu nome em maiúsculas é {nome.upper()}")
print(f"Seu nome em minúsculas é {nome.lower()}")

# Total de letras sem contar os espaços
total_letras = len(nome) - nome.count(" ")
print(f"Seu nome ao todo tem {total_letras} letras")

# Quantidade de letras do primeiro nome usando split()
primeiro_nome = nome.split()[0]
print(f"Seu primeiro nome é {primeiro_nome} e ele tem {len(primeiro_nome)} letras")