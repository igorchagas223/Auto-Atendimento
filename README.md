💳 Auto-Atendimento de Caixa

Um sistema em Python que simula o autoatendimento de um caixa de supermercado.
O programa registra produtos, calcula o total da compra e permite escolher entre várias formas de pagamento, incluindo débito, crédito à vista, parcelado e dinheiro, aplicando automaticamente descontos ou juros.

🧠 Sobre o Projeto

Este projeto foi desenvolvido para treinar:

Estruturas condicionais

Laços de repetição

Cálculos de desconto e juros

Saída de texto formatada

Uso de cores no terminal com ANSI

O usuário pode:

✔ Registrar até 20 produtos
✔ Digitar o preço de cada item
✔ Escolher a forma de pagamento entre opções reais usadas em autoatendimentos:

💳 Débito (à vista)

💳 Crédito à vista — 5% de desconto

💳 Crédito 2x sem juros

💳 Crédito 3x ou mais — 20% de juros

💵 Dinheiro / Cheque — 10% de desconto

O sistema então mostra um resumo completo da compra e do pagamento.

⚙️ Funcionalidades

Registro de até 20 produtos por compra

Cálculo automático do total e subtotais

Opções reais de pagamento usadas em supermercados

Descontos e juros aplicados automaticamente

Terminal colorido usando códigos ANSI

Mensagens claras e organizadas durante o processo

🖥️ Exemplo de Uso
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

=== CARTÃO ===
[ 1 ] Cartão de Débito (à vista)
[ 2 ] Cartão de Crédito - À Vista (5% de desconto)
[ 3 ] Cartão de Crédito - 2x sem juros
[ 4 ] Cartão de Crédito - 3x ou mais (20% de juros)

=== OUTROS PAGAMENTOS ===
[ 5 ] Dinheiro / Cheque (10% de desconto)

Sua opção: 2

--- CRÉDITO À VISTA ---
Valor total: R$ 35.00
Desconto 5%: -R$ 1.75
TOTAL A PAGAR: R$ 33.25

Pagamento aprovado no crédito à vista! 💳😊

🧩 Tecnologias Utilizadas

Python 3.x

Funções padrão (input, print, format)

Códigos ANSI para colorir o terminal

Laços e condicionais

🚀 Como Executar

Certifique-se de ter Python 3 instalado.

Baixe o projeto ou clone o repositório:

git clone https://github.com/seuusuario/auto-atendimento.git


Acesse a pasta:

cd auto-atendimento


Execute o script:

python auto_atendimento.py

⚠️ Observações

Só é permitido registrar até 20 produtos por compra.

Se o usuário escolher uma opção inválida, o sistema exibe um aviso.

Para melhor experiência, use um terminal que suporte cores ANSI (VS Code, Linux, macOS).

📚 Aprendizados

Durante o projeto, foram aplicados:

Condicionais (if, elif, else)

Laços (for)

Cálculo automático com juros e descontos

Validação de entrada

Formatação profissional de texto no terminal
