# Códigos de cor para deixar o texto colorido no terminal
COR_VERDE = '\033[1;32m'
COR_VERMELHA = '\033[1;31m'
RESET = '\033[m'

print('{:=^40}'.format(' AUTO - ATENDIMENTO '))

total_de_produtos_escolhidos = int(input('\nQuantos produtos deseja passar? '))

if total_de_produtos_escolhidos <= 20:
    total_da_compra = 0

    for c in range(1, total_de_produtos_escolhidos + 1):
        produto = float(input(f'\nPreço do {c}º produto: R$ '))
        total_da_compra += produto
        print(f"{f'Total parcial da compra até agora: {COR_VERDE}R$ {total_da_compra:.2f}{RESET}':^200}")

    print('=' * 30)
    print(f'TOTAL DA COMPRA: {COR_VERDE}R$ {total_da_compra:.2f}{RESET}')
    print('=' * 30)

    print('''\nEscolha a forma de pagamento

=== CARTÃO ===
[ 1 ] Cartão de Débito (à vista)
[ 2 ] Cartão de Crédito - À Vista (5% de desconto)
[ 3 ] Cartão de Crédito - 2x sem juros
[ 4 ] Cartão de Crédito - 3x ou mais (20% de juros)

=== OUTROS PAGAMENTOS ===
[ 5 ] Dinheiro / Cheque (10% de desconto)
''')

    opcao = int(input('Sua opção: '))

    # Débito
    if opcao == 1:
        print('\n--- PAGAMENTO NO DÉBITO ---')
        print(f'TOTAL PAGO: {COR_VERDE}R$ {total_da_compra:.2f}{RESET}')
        print('Pagamento aprovado no débito! 💳😊')

    # Crédito à vista
    elif opcao == 2:
        desconto = total_da_compra * 0.05
        total_com_desconto = total_da_compra - desconto

        print('\n--- CRÉDITO À VISTA ---')
        print(f'Valor total: {COR_VERDE}R$ {total_da_compra:.2f}{RESET}')
        print(f'Desconto 5%: -{COR_VERDE}R$ {desconto:.2f}{RESET}')
        print(f'TOTAL A PAGAR: {COR_VERDE}R$ {total_com_desconto:.2f}{RESET}')
        print('Pagamento aprovado no crédito à vista! 💳😊')

    # Crédito 2x
    elif opcao == 3:
        parcela = total_da_compra / 2

        print('\n--- CRÉDITO 2x SEM JUROS ---')
        print(f'2 parcelas de {COR_VERDE}R$ {parcela:.2f}{RESET}')
        print(f'Valor total: {COR_VERDE}R$ {total_da_compra:.2f}{RESET}')
        print('Pagamento aprovado! 💳😊')

    # Crédito 3x+
    elif opcao == 4:
        parcelas = int(input('Número de parcelas (mínimo 3): '))

        if parcelas < 3:
            print('\n⚠️ Ajustado automaticamente para 3 parcelas.')
            parcelas = 3

        juros = total_da_compra * 0.20
        total_com_juros = total_da_compra + juros
        valor_parcela = total_com_juros / parcelas

        print('\n--- CRÉDITO PARCELADO ---')
        print(f'Juros: +{COR_VERDE}R$ {juros:.2f}{RESET}')
        print(f'Total com juros: {COR_VERDE}R$ {total_com_juros:.2f}{RESET}')
        print(f'{parcelas}x de {COR_VERDE}R$ {valor_parcela:.2f}{RESET}')
        print('Pagamento aprovado no crédito parcelado! 💳😊')

    # Dinheiro ou cheque
    elif opcao == 5:
        desconto = total_da_compra * 0.10
        total_com_desconto = total_da_compra - desconto

        print('\n--- PAGAMENTO EM DINHEIRO / CHEQUE ---')
        print(f'Valor total: {COR_VERDE}R$ {total_da_compra:.2f}{RESET}')
        print(f'Desconto 10%: -{COR_VERDE}R$ {desconto:.2f}{RESET}')
        print(f'TOTAL A PAGAR: {COR_VERDE}R$ {total_com_desconto:.2f}{RESET}')
        print('Pagamento confirmado! Obrigado pela compra. 😊')

    else:
        print('\n⚠️ Opção inválida! Escolha de 1 a 5.')

else:
    print('\n' + '=' * 60)
    print(f"{f'⚠️  {COR_VERMELHA}LIMITE DE PRODUTOS EXCEDIDO!{RESET}':^60}")
    print(f"{f'{COR_VERMELHA}Máximo de 20 produtos por compra.{RESET}':^60}")
    print('=' * 60)
