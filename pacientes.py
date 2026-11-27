from validacoes import (
    buscar_por_id,
    gerar_proximo_id,
    ler_inteiro_positivo,
    ler_opcao,
    ler_texto_obrigatorio,
    limpar_separador,
    pausar,
)

pacientes = []


def cadastrar_paciente():
    print("\n--- Cadastrar Paciente ---")
    nome = ler_texto_obrigatorio("Nome completo: ")
    cpf = ler_texto_obrigatorio("CPF: ")

    if any(p["cpf"] == cpf for p in pacientes):
        print("Já existe um paciente cadastrado com este CPF.")
        return

    telefone = ler_texto_obrigatorio("Telefone: ")
    alergias = (
        input("Alergias ou restrições estéticas (opcional): ").strip()
        or "Nenhuma informada"
    )

    novo_paciente = {
        "id": gerar_proximo_id(pacientes),
        "nome": nome,
        "cpf": cpf,
        "telefone": telefone,
        "alergias": alergias,
    }
    pacientes.append(novo_paciente)
    print(f"Paciente '{nome}' cadastrado com sucesso! ID: {novo_paciente['id']}")


def consultar_pacientes():
    print("\n--- Consultar Pacientes ---")
    if not pacientes:
        print("Nenhum paciente cadastrado.")
        return

    termo = input("Filtrar por nome ou ID (ou ENTER para listar todos): ").strip().lower()
    encontrados = [
        p
        for p in pacientes
        if not termo or termo in str(p["id"]) or termo in p["nome"].lower()
    ]

    if not encontrados:
        print("Nenhum paciente corresponde ao filtro.")
        return

    for p in encontrados:
        print(
            f"ID: {p['id']} | Nome: {p['nome']} | CPF: {p['cpf']} | "
            f"Tel: {p['telefone']} | Alergias: {p['alergias']}"
        )


def alterar_paciente():
    print("\n--- Alterar Paciente ---")
    if not pacientes:
        print("Nenhum paciente cadastrado.")
        return

    pid = ler_inteiro_positivo("ID do paciente a alterar: ")
    paciente = buscar_por_id(pacientes, pid)
    if not paciente:
        print("Paciente não encontrado.")
        return

    print(f"Editando: {paciente['nome']} (deixa em branco para manter o valor atual)")
    novo_nome = input(f"Novo nome [{paciente['nome']}]: ").strip()
    novo_tel = input(f"Novo telefone [{paciente['telefone']}]: ").strip()
    novas_alergias = input(f"Novas alergias [{paciente['alergias']}]: ").strip()

    if novo_nome:
        paciente["nome"] = novo_nome
    if novo_tel:
        paciente["telefone"] = novo_tel
    if novas_alergias:
        paciente["alergias"] = novas_alergias

    print("Dados do paciente atualizados com sucesso!")


def excluir_paciente(agendamentos_lista):
    print("\n--- Excluir Paciente ---")
    if not pacientes:
        print("Nenhum paciente cadastrado.")
        return

    pid = ler_inteiro_positivo("ID do paciente a excluir: ")
    paciente = buscar_por_id(pacientes, pid)
    if not paciente:
        print("Paciente não encontrado.")
        return

    tem_agendamento_ativo = any(
        a["paciente_id"] == pid and a.get("status") == "Agendado"
        for a in agendamentos_lista
    )
    if tem_agendamento_ativo:
        print(
            "Não é possível excluir: o paciente possui agendamento(s) com status 'Agendado'."
        )
        return

    pacientes.remove(paciente)
    print(f"Paciente '{paciente['nome']}' removido da memória.")


def menu_pacientes(agendamentos_lista):
    while True:
        limpar_separador()
        print("CLÍNICA ESTÉTICA - GERENCIAR PACIENTES")
        print("=" * 46)
        print("1 - Cadastrar Paciente")
        print("2 - Consultar Pacientes")
        print("3 - Alterar Paciente")
        print("4 - Excluir Paciente")
        print("0 - Voltar ao Menu Principal")
        op = ler_opcao("Escolha uma opção: ", ["1", "2", "3", "4", "0"])

        if op == "1":
            cadastrar_paciente()
            pausar()
        elif op == "2":
            consultar_pacientes()
            pausar()
        elif op == "3":
            alterar_paciente()
            pausar()
        elif op == "4":
            excluir_paciente(agendamentos_lista)
            pausar()
        elif op == "0":
            break