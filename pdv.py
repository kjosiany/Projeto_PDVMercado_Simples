"""
Sistema de PDV (Ponto de Venda) - Simulação de Caixa de Supermercado
=====================================================================

Projeto simples desenvolvido para praticar lógica de programação em Python:
- Dicionários (banco de dados de produtos)
- Estruturas de repetição (while)
- Estruturas condicionais (if/elif/else)
- Funções
- Formatação de saída no terminal

Autor: (seu nome aqui)
"""

# ----------------------------------------------------------------------
# Cadastro de produtos
# ----------------------------------------------------------------------
PRODUTOS = {
    "001": {"nome": "Arroz 5kg", "preco": 24.90},
    "002": {"nome": "Feijão 1kg", "preco": 8.50},
    "003": {"nome": "Macarrão 500g", "preco": 4.30},
    "004": {"nome": "Óleo de Soja 900ml", "preco": 7.20},
    "005": {"nome": "Açúcar 1kg", "preco": 5.10},
    "006": {"nome": "Café 500g", "preco": 15.90},
    "007": {"nome": "Leite 1L", "preco": 4.80},
    "008": {"nome": "Sabonete", "preco": 2.50},
}

VALOR_MINIMO_DESCONTO = 100.00
PERCENTUAL_DESCONTO = 0.10
def exibir_cabecalho():
    """Exibe o cabeçalho inicial do sistema."""
    print("=" * 50)
    print("        SUPERMERCADO  - CAIXA 01".center(50))
    print("=" * 50)
    print("Digite o código do produto e pressione a tecla Enter.")
    print("Digite 'F' para finalizar a compra.\n")


def exibir_produtos_disponiveis():
    """Mostra a lista de produtos cadastrados, como uma tabela de preços."""
    print("-" * 50)
    print("PRODUTOS DISPONÍVEIS:")
    for codigo, dados in PRODUTOS.items():
        print(f"  [{codigo}] {dados['nome']:<20} R$ {dados['preco']:.2f}")
    print("-" * 50)


def buscar_produto(codigo):
    """
    Busca um produto no dicionário PRODUTOS pelo código informado.
    """
    return PRODUTOS.get(codigo)


def aplicar_desconto(valor_total):
    """
    Aplica 10% de desconto caso o valor total ultrapasse o valor mínimo.
    Retorna uma tupla: (valor_final, valor_do_desconto)
    """
    if valor_total > VALOR_MINIMO_DESCONTO:
        desconto = valor_total * PERCENTUAL_DESCONTO
        valor_final = valor_total - desconto
        return valor_final, desconto
    return valor_total, 0.0


def calcular_troco(valor_total, valor_pago):
    """Calcula o troco a partir do valor pago em dinheiro."""
    return valor_pago - valor_total


def ler_valor_pago():
    """
    Solicita o valor pago em dinheiro,
    garantindo que seja um número válido.
    """
    while True:
        entrada = input("Valor pago em dinheiro: R$ ").replace(",", ".")
        try:
            return float(entrada)
        except ValueError:
            print("Valor inválido! Digite apenas números (ex: 50.00).")


def finalizar_compra(carrinho, total_bruto):
    """
    Exibe o resumo da compra, aplica desconto (se houver),
    solicita o pagamento e calcula o troco.
    """
    print("\n" + "=" * 50)
    print("RESUMO DA COMPRA".center(50))
    print("=" * 50)

    for item in carrinho:
        print(f"  {item['nome']:<20} R$ {item['preco']:.2f}")

    total_final, desconto = aplicar_desconto(total_bruto)

    print("-" * 50)
    print(f"  Subtotal: R$ {total_bruto:.2f}")
    if desconto > 0:
        print(f"  Desconto (10%): - R$ {desconto:.2f}")
    print(f"  TOTAL A PAGAR: R$ {total_final:.2f}")
    print("=" * 50)

    if total_final > 0:
        valor_pago = ler_valor_pago()

        while valor_pago < total_final:
            print("Valor insuficiente para pagamento!")
            valor_pago = ler_valor_pago()

        troco = calcular_troco(total_final, valor_pago)
        print(f"\nTROCO: R$ {troco:.2f}")

    print("\nObrigado pela preferência! Volte sempre! :)")


def iniciar_caixa():
    """Função principal: controla o fluxo do caixa (loop de leitura de itens)."""
    exibir_cabecalho()
    exibir_produtos_disponiveis()

    carrinho = []
    total = 0.0

    while True:
        codigo = input("\nCódigo do produto (ou 'F' para finalizar): ").strip().upper()

        if codigo == "F":
            break

        produto = buscar_produto(codigo)

        if produto:
            carrinho.append(produto)
            total += produto["preco"]
            print(f"Adicionado: {produto['nome']} - R$ {produto['preco']:.2f}")
            print(f"Total parcial: R$ {total:.2f}")
        else:
            print("Código não encontrado! Tente novamente.")

    if carrinho:
        finalizar_compra(carrinho, total)
    else:
        print("\nNenhum item foi adicionado. Compra cancelada.")


if __name__ == "__main__":
    iniciar_caixa()