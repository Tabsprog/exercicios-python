cidade = str(input("Em que cidade você nasceu? ")).strip()

comeca_com_santo = cidade[:5].upper() == "SANTO"

print(comeca_com_santo)