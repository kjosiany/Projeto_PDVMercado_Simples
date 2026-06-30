# 🛒 PDV Supermercado - Simulação de Caixa em Python

Projeto simples desenvolvido em Python para praticar e demonstrar lógica de
programação: estruturas condicionais, laços de repetição, dicionários e
funções, simulando o funcionamento de um caixa de supermercado (PDV) direto
no terminal.

## 📋 Funcionalidades

- Cadastro de produtos (código, nome e preço) usando um dicionário Python.
- Leitura contínua de códigos de produtos digitados pelo usuário.
- Soma automática dos itens no "carrinho de compras".
- Finalização da compra digitando `F`.
- Regra de desconto: compras acima de R$ 100,00 recebem **10% de desconto**
  automaticamente.
- Cálculo de troco a partir do valor pago em dinheiro.
- Validação de valores digitados (evita erros com texto inválido).
- Código organizado em funções, facilitando leitura e manutenção.

## 🛍️ Produtos cadastrados

| Código | Produto              | Preço     |
|--------|----------------------|-----------|
| 001    | Arroz 5kg            | R$ 24,90  |
| 002    | Feijão 1kg           | R$ 8,50   |
| 003    | Macarrão 500g        | R$ 4,30   |
| 004    | Óleo de Soja 900ml   | R$ 7,20   |
| 005    | Açúcar 1kg           | R$ 5,10   |
| 006    | Café 500g            | R$ 15,90  |
| 007    | Leite 1L             | R$ 4,80   |
| 008    | Sabonete             | R$ 2,50   |

> Para adicionar novos produtos, basta incluir uma nova entrada no
> dicionário `PRODUTOS`, dentro do arquivo `pdv.py`.

## ▶️ Como executar

1. Certifique-se de ter o **Python 3** instalado.
2. Clone este repositório ou baixe o arquivo `pdv.py`.
3. No terminal, navegue até a pasta do projeto e execute:

```bash
python pdv.py
```

4. Digite os códigos dos produtos para adicioná-los ao carrinho.
5. Digite `F` quando quiser finalizar a compra.
6. Informe o valor pago em dinheiro para ver o cálculo do troco.

## 💻 Exemplo de uso

```
Código do produto (ou 'F' para finalizar): 001
Adicionado: Arroz 5kg - R$ 24.90
Total parcial: R$ 24.90

Código do produto (ou 'F' para finalizar): 006
Adicionado: Café 500g - R$ 15.90
Total parcial: R$ 40.80

Código do produto (ou 'F' para finalizar): F

==================================================
                RESUMO DA COMPRA
==================================================
  Arroz 5kg            R$ 24.90
  Café 500g            R$ 15.90
--------------------------------------------------
  TOTAL A PAGAR: R$ 40.80
==================================================
Valor pago em dinheiro: R$ 50.00

TROCO: R$ 9.20
```

## 🧠 Conceitos de Python praticados

- Dicionários (estrutura usada como "banco de dados")
- Laços `while` para controle de fluxo
- Estruturas condicionais `if` / `elif` / `else`
- Funções para organização e reutilização de código
- Tratamento de erros com `try` / `except`
- Formatação de strings (f-strings)

## 🚀 Próximos passos (ideias de evolução)

- Separar os produtos em um arquivo `.json` externo.
- Adicionar opção de remover itens do carrinho.
- Permitir múltiplas formas de pagamento (cartão, PIX).
- Gerar um arquivo de "nota fiscal" em `.txt` ao final da compra.

---

Projeto feito para fins de estudo e prática de lógica de programação em Python. 🐍
