from funcoes import tratar_produtos, tratar_pedidos


def main():

    (
        total_produtos,
        categorias_corrigidas,
        dimensoes_corrigidas
    ) = tratar_produtos()

    (
        total_pedidos,
        datas_convertidas,
        pedidos_cancelados,
        datas_entrega_vazias,
        cancelados_sem_entrega
    ) = tratar_pedidos()

    print("\n" + "=" * 50)
    print("RELATÓRIO FINAL DE SANITIZAÇÃO")
    print("=" * 50)

    print("\nDADOS DE PRODUTOS")
    print(f"Total de produtos processados: {total_produtos}")
    print(f"Categorias corrigidas: {categorias_corrigidas}")
    print(f"Dimensões corrigidas: {dimensoes_corrigidas}")

    print("\nDADOS DE PEDIDOS")
    print(f"Total de pedidos processados: {total_pedidos}")
    print(f"Datas convertidas: {datas_convertidas}")
    print(f"Pedidos cancelados: {pedidos_cancelados}")
    print(f"Datas de entrega vazias: {datas_entrega_vazias}")
    print(f"Cancelados sem entrega: {cancelados_sem_entrega}")

    print("\nVALIDAÇÃO DA REGRA DE NEGÓCIO")

    if datas_entrega_vazias == cancelados_sem_entrega:
        print(
            "Hipótese confirmada: todas as datas de entrega "
            "vazias pertencem a pedidos cancelados."
        )
    else:
        print(
            "Hipótese não confirmada: existem pedidos com "
            "data de entrega vazia que não estão cancelados."
        )

    print("\nArquivos gerados:")
    print("- produtos_tratados.csv")
    print("- pedidos_tratados.csv")

    print("\nProcessamento concluído com sucesso!")


if __name__ == "__main__":
    main()