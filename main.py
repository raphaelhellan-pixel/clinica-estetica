from agendamentos import (
    agendamentos,
    exibir_resumo_geral,
    menu_agendamentos,
)
from pacientes import menu_pacientes, pacientes
from procedimentos import menu_procedimentos, procedimentos
from validacoes import ler_opcao, limpar_separador, pausar


def exibir_menu_principal():
    while True:
        limpar_separador()
        print("         CLÍNICA ESTÉTICA - SISTEMA DE GESTÃO")
        print("=" * 46)
        print("1 - Gerenciar Pacientes")
        print("2 - Gerenciar Procedimentos Estéticos")
        print("3 - Gerenciar Agendamentos")
        print("4 - Resumo Geral (Memória)")
        print("0 - Sair do Sistema")
        print("=" * 46)

        opcao = ler_opcao("Digite a opção desejada: ", ["1", "2", "3", "4", "0"])

        if opcao == "1":
            menu_pacientes(agendamentos)
        elif opcao == "2":
            menu_procedimentos(agendamentos)
        elif opcao == "3":
            menu_agendamentos(pacientes, procedimentos)
        elif opcao == "4":
            exibir_resumo_geral(pacientes, procedimentos)
            pausar()
        elif opcao == "0":
            print("\nEncerrando o sistema. Os dados em memória serão perdidos.")
            break


if __name__ == "__main__":
    exibir_menu_principal()