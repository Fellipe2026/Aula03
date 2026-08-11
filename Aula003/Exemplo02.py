preco_unitario = input('valor do ingresso: ') # '20'
preco_unitario = float(preco_unitario) #20.0 

Valor_disponivel = float(input('informe o valor disponivel'))

quantidade = Valor_disponivel //preco_unitario
troco = Valor_disponivel % preco_unitario

print(f'{quantidade}')
print(f'troco de R$ {troco}')