real = float(input("Quanto dinheiro você tem na carteira? R$"))
cotacao_dolar = 5.86
dolar = real / cotacao_dolar
print("Com R${:.2f} você pode comprar US${:.2f} (cotação de 24/11/2026: R${:.2f})".format(real, dolar, cotacao_dolar))