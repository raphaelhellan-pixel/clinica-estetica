from validacoes import (
    buscar_por_id,
    gerar_proximo_id,
    ler_data_valida,
    ler_hora_valida,
    ler_inteiro_positivo,
    ler_opcao,
    limpar_separador,
    pausar,
)

agendamentos = []


def verificar_alerta_alergia(paciente):
    """
    Exibe alerta no terminal se o paciente possuir alergias ou restrições
    e solicita confirmação antes de prosseguir com o agendamento.
    """
    alergias = paciente.get("alergias", "").strip()
    if alergias and alergias.lower() != "nenhuma informada":
        print("\n" + "!" * 46)
        print(f"ALERTA DE ALERGIA / RESTRIÇÃO ESTÉTICA!")
        print(f"Paciente: {paciente['nome']}")
        print(f"Observação: {alergias}")
        print("!" * 46)
        confirmar = (
            input("Deseja prosseguir mesmo assim com o agendamento? (s/N): ")
            .strip()
            .lower()
        )
        if confirmar != "s":
            print("Agendamento cancelado por precaução clínica.")
            return False
    return True


def cadastrar_agendamento(pacientes_lista, procedimentos_lista):
    print("\n--- Novo Agendamento ---")
    if not pacientes_lista or not procedimentos_lista:
        print("É necessário ter pelo menos 1 paciente e 1 procedimento cadastrados.")
        return

    pid = ler_inteiro_positivo("ID do paciente: ")
    paciente = buscar_por_id(pacientes_lista, pid)
    if not paciente:
        print("Paciente não encontrado.")
        return

    # Verifica e alerta sobre alergias antes de escolher o procedimento
    if not verificar_alerta_alergia(paciente):
        return

    proc_id = ler_inteiro_positivo("ID do procedimento: ")
    procedimento = buscar_por_id(procedimentos_lista, proc_id)
    if not procedimento:
        print("Procedimento não encontrado.")
        return

    if not procedimento.get("ativo", True):
        print("Este procedimento está INATIVO e não pode ser agendado.")
        return

    data = ler_data_valida("Data do atendimento (DD/MM/AAAA): ")
    hora = ler_hora_valida("Horário do atendimento (HH:MM): ")

    conflito = any(
        a["data"] == data and a["hora"] == hora and a["status"] == "Agendado"
        for a in agendamentos
    )
    if conflito:
        print(
            f"Conflito de horário: já existe um agendamento ativo em {data} às {hora}."
        )
        return

    novo_ag = {
        "id": gerar_proximo_id(agendamentos),
        "paciente_id": pid,
        "procedimento_id": proc_id,
        "data": data,
        "hora": hora,
        "valor_cobrado": procedimento["valor"],
        "status": "Agendado",
    }
    agendamentos.append(novo_ag)
    print(
        f"\nAgendamento #{novo_ag['id']} criado para '{paciente['nome']}' "
        f"({procedimento['nome']}) em {data} às {hora} - R$ {novo_ag['valor_cobrado']:.2f}."
    )


def consultar_agendamentos(pacientes_lista, procedimentos_lista):
    print("\n--- Consultar Agendamentos ---")
    if not agendamentos:
        print("Nenhum agendamento registado.")
        return

    for a in agendamentos:
        pac = buscar_por_id(pacientes_lista, a["paciente_id"])
        proc = buscar_por_id(procedimentos_lista, a["procedimento_id"])
        nome_pac = pac["nome"] if pac else f"ID {a['paciente_id']}"
        nome_proc = proc["nome"] if proc else f"ID {a['procedimento_id']}"
        alergia_info = ""
        if pac and pac.get("alergias", "").lower() != "nenhuma informada":
            alergia_info = f" | [Alerta: {pac['alergias']}]"

        print(
            f"ID: {a['id']} | Data/Hora: {a['data']} {a['hora']} | "
            f"Paciente: {nome_pac} | Procedimento: {nome_proc} | "
            f"Valor: R$ {a['valor_cobrado']:.2f} | Status: {a['status']}{alergia_info}"
        )


def alterar_agendamento():
    print("\n--- Alterar Status / Horário do Agendamento ---")
    if not agendamentos:
        print("Nenhum agendamento registado.")
        return

    aid = ler_inteiro_positivo("ID do agendamento: ")
    ag = buscar_por_id(agendamentos, aid)
    if not ag:
        print("Agendamento não encontrado.")
        return

    print(
        f"Atual -> Data: {ag['data']} | Hora: {ag['hora']} | Status: {ag['status']}"
    )
    print("1 - Concluir atendimento")
    print("2 - Cancelar agendamento")
    print("3 - Reagendar data/hora")
    op = ler_opcao("Escolha uma ação: ", ["1", "2", "3"])

    if op == "1":
        ag["status"] = "Concluído"
        print("Agendamento marcado como 'Concluído'.")
    elif op == "2":
        ag["status"] = "Cancelado"
        print("Agendamento marcado como 'Cancelado'.")
    elif op == "3":
        nova_data = ler_data_valida("Nova data (DD/MM/AAAA): ")
        nova_hora = ler_hora_valida("Nova hora (HH:MM): ")
        conflito = any(
            outro["id"] != ag["id"]
            and outro["data"] == nova_data
            and outro["hora"] == nova_hora
            and outro["status"] == "Agendado"
            for outro in agendamentos
        )
        if conflito:
            print("Conflito: já existe outro agendamento ativo nessa data e hora.")
            return
        ag["data"] = nova_data
        ag["hora"] = nova_hora
        ag["status"] = "Agendado"
        print("Agendamento reagendado com sucesso!")


def excluir_agendamento():
    print("\n--- Excluir Agendamento ---")
    if not agendamentos:
        print("Nenhum agendamento registado.")
        return

    aid = ler_inteiro_positivo("ID do agendamento a excluir: ")
    ag = buscar_por_id(agendamentos, aid)
    if not ag:
        print("Agendamento não encontrado.")
        return

    agendamentos.remove(ag)
    print(f"Agendamento #{aid} removido da memória.")


def exibir_resumo_geral(pacientes_lista, procedimentos_lista):
    total_concluido = sum(
        a["valor_cobrado"] for a in agendamentos if a.get("status") == "Concluído"
    )
    total_agendado = sum(
        a["valor_cobrado"] for a in agendamentos if a.get("status") == "Agendado"
    )

    print("\n--- Resumo Geral da Clínica (Em Memória) ---")
    print(f"Pacientes cadastrados: {len(pacientes_lista)}")
    print(f"Procedimentos cadastrados: {len(procedimentos_lista)}")
    print(f"Total de agendamentos: {len(agendamentos)}")
    print(f"Valor em atendimentos concluídos: R$ {total_concluido:.2f}")
    print(f"Valor previsto em agendamentos ativos: R$ {total_agendado:.2f}")


def menu_agendamentos(pacientes_lista, procedimentos_lista):
    while True:
        limpar_separador()
        print("CLÍNICA ESTÉTICA - GERENCIAR AGENDAMENTOS")
        print("=" * 46)
        print("1 - Novo Agendamento")
        print("2 - Consultar Agendamentos")
        print("3 - Alterar Status / Reagendar")
        print("4 - Excluir Agendamento")
        print("0 - Voltar ao Menu Principal")
        op = ler_opcao("Escolha uma opção: ", ["1", "2", "3", "4", "0"])

        if op == "1":
            cadastrar_agendamento(pacientes_lista, procedimentos_lista)
            pausar()
        elif op == "2":
            consultar_agendamentos(pacientes_lista, procedimentos_lista)
            pausar()
        elif op == "3":
            alterar_agendamento()
            pausar()
        elif op == "4":
            excluir_agendamento()
            pausar()
        elif op == "0":
            break