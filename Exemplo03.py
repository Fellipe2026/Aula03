preco = float(input(f'preco do produto:'))
quantidade = int(input (f'Quantidade Comprada:'))

#processamento
total = preco * quantidade
desconto  = total * 0.1 #desconto de 10%
valor_pagar = total - desconto

print(30*'=')
print(f"valor total: R$")



print(f'valor total: R${total}')
print(f'valor a pagar: R$ {valor_pagar}')
print(f'desconto de R${desconto}')
