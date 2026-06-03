import csv
import re
from datetime import datetime


def limpar_categoria(categoria):
    """
    Limpa e padroniza o nome da categoria.
    """

    if categoria.strip() == "":
        return "sem categoria"

    categoria = categoria.strip().lower()

    # Remove caracteres especiais
    categoria = re.sub(r"[^a-z0-9 ]", "", categoria)

    return categoria


def converter_data(data):
    """
    Converte a data do formato original
    para o formato brasileiro.
    """

    if data.strip() == "":
        return ""

    try:
        data_convertida = datetime.strptime(
            data,
            "%Y-%m-%d %H:%M:%S"
        )

        return data_convertida.strftime("%d/%m/%Y")

    except ValueError:
        return data


def tratar_produtos():

    total_produtos = 0
    categorias_corrigidas = 0
    dimensoes_corrigidas = 0

    produtos_tratados = []

    with open(
        "olist_products_dataset.csv",
        "r",
        encoding="utf-8"
    ) as arquivo:

        leitor = csv.DictReader(arquivo)

        for linha in leitor:

            total_produtos += 1

            # Verifica categoria vazia
            if linha["product_category_name"].strip() == "":
                categorias_corrigidas += 1

            linha["product_category_name"] = limpar_categoria(
                linha["product_category_name"]
            )

            medidas = [
                "product_weight_g",
                "product_length_cm",
                "product_height_cm",
                "product_width_cm"
            ]

            for medida in medidas:

                if linha[medida].strip() == "":

                    # Optei por substituir os valores vazios por 0.
                    # Assim o registro não precisa ser descartado
                    # e continua disponível para futuras análises.
                    linha[medida] = "0"

                    dimensoes_corrigidas += 1

            produtos_tratados.append(linha)

    with open(
        "produtos_tratados.csv",
        "w",
        newline="",
        encoding="utf-8"
    ) as arquivo_saida:

        escritor = csv.DictWriter(
            arquivo_saida,
            fieldnames=produtos_tratados[0].keys()
        )

        escritor.writeheader()
        escritor.writerows(produtos_tratados)

    return (
        total_produtos,
        categorias_corrigidas,
        dimensoes_corrigidas
    )


def tratar_pedidos():

    total_pedidos = 0
    datas_convertidas = 0
    pedidos_cancelados = 0
    datas_entrega_vazias = 0
    cancelados_sem_entrega = 0

    pedidos_tratados = []

    with open(
        "olist_orders_dataset.csv",
        "r",
        encoding="utf-8"
    ) as arquivo:

        leitor = csv.DictReader(arquivo)

        for linha in leitor:

            total_pedidos += 1

            if linha["order_approved_at"].strip() != "":
                datas_convertidas += 1

            linha["order_approved_at"] = converter_data(
                linha["order_approved_at"]
            )

            if linha["order_status"] == "canceled":
                pedidos_cancelados += 1

            if linha["order_delivered_customer_date"].strip() == "":

                datas_entrega_vazias += 1

                if linha["order_status"] == "canceled":
                    cancelados_sem_entrega += 1

            pedidos_tratados.append(linha)

    with open(
        "pedidos_tratados.csv",
        "w",
        newline="",
        encoding="utf-8"
    ) as arquivo_saida:

        escritor = csv.DictWriter(
            arquivo_saida,
            fieldnames=pedidos_tratados[0].keys()
        )

        escritor.writeheader()
        escritor.writerows(pedidos_tratados)

    return (
        total_pedidos,
        datas_convertidas,
        pedidos_cancelados,
        datas_entrega_vazias,
        cancelados_sem_entrega
    )