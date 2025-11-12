💳 Auto-Atendimento de Caixa

Um pequeno sistema em Python que simula o autoatendimento de um caixa de supermercado.
O programa permite registrar produtos, calcular o total da compra e escolher diferentes formas de pagamento com descontos ou juros.

🧠 Sobre o Projeto

Esse projeto foi criado com o objetivo de praticar estruturas condicionais, laços de repetição, operações matemáticas e formatos de saída no terminal usando Python.

Durante a execução, o usuário:

Informa quantos produtos deseja registrar (máximo de 20).

Digita o preço de cada produto.

Escolhe a forma de pagamento desejada:

💵 À vista em dinheiro ou cheque → 10% de desconto

💳 À vista no cartão → 5% de desconto

💳 2x no cartão → preço normal

💳 3x ou mais no cartão → 20% de juros

O programa calcula automaticamente o valor final com base na opção escolhida e mostra um resumo detalhado do pagamento.

⚙️ Funcionalidades

Registro de até 20 produtos por compra

Cálculo automático do total e subtotais

Opções de desconto ou parcelamento com juros

Mensagens coloridas no terminal (usando códigos ANSI)

Exibição organizada dos valores e resultados

🖥️ Exemplo de uso
========================================
           AUTO - ATENDIMENTO           
========================================

Quantos produtos deseja passar? 3

Preço do 1º produto: R$ 10.00
Preço do 2º produto: R$ 5.00
Preço do 3º produto: R$ 20.00

==============================
TOTAL DA COMPRA: R$ 35.00
==============================

Escolha a forma de pagamento

[ 1 ] À vista dinheiro/cheque (10% de desconto)
[ 2 ] À vista no cartão (5% de desconto)
[ 3 ] Em até 2x no cartão (preço normal)
[ 4 ] 3x ou mais no cartão (20% de juros)
Sua opção: 1

--- RESUMO DO PAGAMENTO ---
Valor total da compra:     R$ 35.00
Desconto de 10% aplicado: -R$ 3.50
------------------------------
TOTAL A PAGAR:             R$ 31.50
------------------------------

Pagamento confirmado! Obrigado por comprar conosco. 😊

🧩 Tecnologias utilizadas

Python 3.x

Módulos padrão (print, input, format, etc.)

Sequências de escape ANSI (para colorir textos no terminal)

🚀 Como executar

Certifique-se de ter o Python 3 instalado em seu computador.

Baixe o arquivo do projeto (auto_atendimento.py) ou clone este repositório:

git clone https://github.com/seuusuario/auto-atendimento.git


No terminal, entre na pasta do projeto:

cd auto-atendimento


Execute o script:

python auto_atendimento.py

⚠️ Observações

O programa limita o número de produtos a 20 para evitar erros de entrada.

Caso o usuário insira uma opção de pagamento inválida, o sistema mostra um alerta.

Funciona melhor em terminais que suportam cores ANSI (como o terminal do Linux, macOS ou VSCode).

📚 Aprendizados

Durante o desenvolvimento deste projeto, foram trabalhados:

Estruturas condicionais (if, elif, else)

Estruturas de repetição (for)

Manipulação de strings e formatação de texto

Validação básica de entrada do usuário

Lógica de cálculo de descontos e juros

💡 Possíveis melhorias futuras

Adicionar validação para impedir entrada de valores negativos ou letras.

Implementar um sistema de notas fiscais em arquivo .txt.

Criar uma interface gráfica com Tkinter ou PySimpleGUI.

Permitir mais de 20 produtos com controle automático de lotes.
