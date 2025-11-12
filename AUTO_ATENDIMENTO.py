# Códigos de cor para deixar o texto colorido no terminal
COR_VERDE = '\033[1;32m'
COR_VERMELHA = '\033[1;31m'
RESET = '\033[m'

# Cabeçalho do programa
print('{:=^40}'.format(' AUTO - ATENDIMENTO '))

# Pergunta quantos produtos o cliente quer passar
total_de_produtos_escolhidos = int(input('\nQuantos produtos deseja passar? '))

# Só permite até 20 produtos por vez
if total_de_produtos_escolhidos <= 20:
    total_da_compra = 0

    # Lê o preço de cada produto e soma ao total
    for c in range(1, total_de_produtos_escolhidos + 1):
        produto = float(input(f'\nPreço do {c}º produto: R$ '))
        total_da_compra += produto
        print(f"{f'Total parcial da compra até agora: {COR_VERDE}R$ {total_da_compra:.2f}{RESET}':^200}")
        
    # Mostra o total final da compra
    print('=' * 30)
    print(f'TOTAL DA COMPRA: {COR_VERDE}R$ {total_da_compra:.2f}{RESET}')
    print('=' * 30)

    # Menu de formas de pagamento
    print('''\nEscolha a forma de pagamento

[ 1 ] À vista dinheiro/cheque (10% de desconto)
[ 2 ] À vista no cartão (5% de desconto)
[ 3 ] Em até 2x no cartão (preço normal)
[ 4 ] 3x ou mais no cartão (20% de juros)''')

    opcao = int(input('Sua opção: '))

    # Pagamento à vista em dinheiro ou cheque (10% de desconto)
    if opcao == 1:
        desconto = total_da_compra * 0.10
        total_com_desconto = total_da_compra - desconto

        print('\n--- RESUMO DO PAGAMENTO ---')
        print(f'Valor total da compra:     {COR_VERDE}R$ {total_da_compra:.2f}{RESET}')
        print(f'Desconto de 10% aplicado: -{COR_VERDE}R$ {desconto:.2f}{RESET}')
        print('------------------------------')
        print(f'TOTAL A PAGAR:             {COR_VERDE}R$ {total_com_desconto:.2f}{RESET}')
        print('------------------------------')
        print('\nPagamento confirmado! Obrigado por comprar conosco. 😊')

    # Pagamento à vista no cartão (5% de desconto)
    elif opcao == 2:
        desconto = total_da_compra * 0.05
        total_com_desconto = total_da_compra - desconto

        print('\n--- RESUMO DO PAGAMENTO ---')
        print(f'Valor total da compra:     {COR_VERDE}R$ {total_da_compra:.2f}{RESET}')
        print(f'Desconto de 5% aplicado:  {COR_VERDE}-R$ {desconto:.2f}{RESET}')
        print('------------------------------')
        print(f'TOTAL A PAGAR:             {COR_VERDE}R$ {total_com_desconto:.2f}{RESET}')
        print('------------------------------')
        print('\nPagamento realizado com sucesso no cartão! Obrigado por comprar conosco. 💳😊')

    # Pagamento em 2x sem juros
    elif opcao == 3:
        parcela = total_da_compra / 2

        print('\n--- RESUMO DO PAGAMENTO ---')
        print(f'Valor total da compra:   {COR_VERDE}R$ {total_da_compra:.2f}{RESET}')
        print('Pagamento em:            2x no cartão (sem juros)')
        print(f'Valor de cada parcela:   {COR_VERDE}R$ {parcela:.2f}{RESET}')
        print('------------------------------')
        print(f'TOTAL A PAGAR:           {COR_VERDE}R$ {total_da_compra:.2f}{RESET}')
        print('------------------------------')
        print('\nCompra parcelada em 2x no cartão! Obrigado por comprar conosco. 💳😊')

    # Pagamento em 3x ou mais, com juros de 20%
    elif opcao == 4:
        parcelas = int(input('\nEm quantas parcelas deseja dividir? (mínimo 3x): '))

        # Se o cliente colocar menos de 3, o sistema corrige automaticamente
        if parcelas < 3:
            print('\n⚠️  O número mínimo de parcelas é 3x.')
            print('O sistema ajustou automaticamente para 3 parcelas.')
            parcelas = 3

        juros = total_da_compra * 0.20
        total_com_juros = total_da_compra + juros
        valor_parcela = total_com_juros / parcelas

        print('\n--- RESUMO DO PAGAMENTO ---')
        print(f'Valor total da compra (sem juros): {COR_VERDE}R$ {total_da_compra:.2f}{RESET}')
        print(f'Juros de 20% aplicados:            {COR_VERDE}+R$ {juros:.2f}{RESET}')
        print('--------------------------------------')
        print(f'Valor total com juros:              {COR_VERDE}R$ {total_com_juros:.2f}{RESET}')
        print(f'Pagamento em:                       {parcelas}x no cartão')
        print(f'Valor de cada parcela:              {COR_VERDE}R$ {valor_parcela:.2f}{RESET}')
        print('--------------------------------------')
        print(f'TOTAL A PAGAR:                      {COR_VERDE}R$ {total_com_juros:.2f}{RESET}')
        print('--------------------------------------')
        print('\nCompra parcelada com sucesso com 20% de juros! Obrigado por comprar conosco. 💳😊')

    # Caso o usuário digite uma opção que não existe
    else:
        print('\n⚠️ Opção inválida!')
        print('Por favor, escolha uma opção válida: 1, 2, 3 ou 4.')

# Se o número de produtos for maior que 20, o sistema não permite continuar
else:
    print('\n' + '=' * 60)
    print(f"{f'⚠️  {COR_VERMELHA}LIMITE DE PRODUTOS EXCEDIDO!{RESET}':^60}")
    print(f"{f'{COR_VERMELHA}Por favor, insira no máximo 20 produtos por atendimento.{RESET}':^60}")
    print(f"{f'{COR_VERMELHA}Caso deseje registrar mais itens, inicie uma nova compra.{RESET} 🛒':^60}")
    print('=' * 60)
