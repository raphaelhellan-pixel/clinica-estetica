from validacoes import (
    buscar_por_id,
    gerar_proximo_id,
    ler_float_positivo,
    ler_inteiro_positivo,
    ler_opcao,
    ler_texto_obrigatorio,
    limpar_separador,
    pausar,
)

procedimentos = []


def cadastrar_procedimento():
    print("\n--- Cadastrar Procedimento Estético ---")
    nome = ler_texto_obrigatorio("Nome do procedimento (ex.: Limpeza de Pele, Botox): ")
    categoria = ler_texto_obrigatorio("Categoria (ex.: Facial, Corporal, Injetável): ")
    duracao = ler_inteiro_positivo("Duração estimada (minutos): ")
    valor = ler_float_positivo("Valor do procedimento (R$): ")

    novo_proc = {
        "id": gerar_proximo_id(procedimentos),
        "nome": nome,
        "categoria": categoria,
        "duracao_min": duracao,
        "valor": valor,
        "ativo": True,
    }
    procedimentos.append(novo_proc)
    print(f"Procedimento '{nome}' cadastrado com sucesso! ID: {novo_proc['id']}")


def consultar_procedimentos():
    print("\n--- Consultar Procedimentos Estéticos ---")
    if not procedimentos:
        print("Nenhum procedimento cadastrado.")
        return

    for p in procedimentos:
        estado = "Ativo" if p.get("ativo", True) else "Inativo"
        print(
            f"ID: {p['id']} | Nome: {p['nome']} | Categoria: {p['categoria']} | "
            f"Duração: {p['duracao_min']} min | Valor: R$ {p['valor']:.2f} | Status: {estado}"
        )


def alterar_procedimento():
    print("\n--- Alterar Procedimento Estético ---")
    if not procedimentos:
        print("Nenhum procedimento cadastrado.")
        return

    proc_id = ler_inteiro_positivo("ID do procedimento a alterar: ")
    proc = buscar_por_id(procedimentos, proc_id)
    if not proc:
        print("Procedimento não encontrado.")
        return

    novo_nome = input(f"Novo nome [{proc['nome']}]: ").strip()
    nova_cat = input(f"Nova categoria [{proc['categoria']}]: ").strip()
    novo_valor_str = (
        input(f"Novo valor [{proc['valor']:.2f}]: ").strip().replace(",", ".")
    )
    alternar_status = (
        input("Alternar status Ativo/Inativo? (s/N): ").strip().lower()
    )

    if novo_nome:
        proc["nome"] = novo_nome
    if nova_cat:
        proc["categoria"] = nova_cat
    if novo_valor_str:
        try:
            v = float(novo_valor_str)
            if v > 0:
                proc["valor"] = round(v, 2)
            else:
                print("Valor ignorado (deve ser maior que zero).")
        except ValueError:
            print("Valor inválido ignorado.")

    if alternar_status == "s":
        proc["ativo"] = not proc.get("ativo", True)

    print("Procedimento atualizado com sucesso!")


def excluir_procedimento(agendamentos_lista):
    print("\n--- Excluir Procedimento Estético ---")
    if not procedimentos:
        print("Nenhum procedimento cadastrado.")
        return

    proc_id = ler_inteiro_positivo("ID do procedimento a excluir: ")
    proc = buscar_por_id(procedimentos, proc_id)
    if not proc:
        print("Procedimento não encontrado.")
        return

    em_uso = any(
        a["procedimento_id"] == proc_id and a.get("status") == "Agendado"
        for a in agendamentos_lista
    )
    if em_uso:
        print(
            "Não é possível excluir: existem agendamentos 'Agendados' para este procedimento."
        )
        return

    procedimentos.remove(proc)
    print(f"Procedimento '{proc['nome']}' removido da memória.")


def menu_procedimentos(agendamentos_lista):
    while True:
        limpar_separador()
        print("CLÍNICA ESTÉTICA - GERENCIAR PROCEDIMENTOS")
        print("=" * 46)
        print("1 - Cadastrar Procedimento")
        print("2 - Consultar Procedimentos")
        print("3 - Alterar Procedimento")
        print("4 - Excluir Procedimento")
        print("0 - Voltar ao Menu Principal")
        op = ler_opcao("Escolha uma opção: ", ["1", "2", "3", "4", "0"])

        if op == "1":
            cadastrar_procedimento()
            pausar()
        elif op == "2":
            consultar_procedimentos()
            pausar()
        elif op == "3":
            alterar_procedimento()
            pausar()
        elif op == "4":
            excluir_procedimento(agendamentos_lista)
            pausar()
        elif op == "0":
            break