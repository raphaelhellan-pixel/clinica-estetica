from datetime import datetime


def limpar_separador():
    print("\n" + "=" * 46)


def pausar():
    input("\nPressiona ENTER para continuar...")


def gerar_proximo_id(lista):
    if not lista:
        return 1
    return max(item.get("id", 0) for item in lista) + 1


def buscar_por_id(lista, item_id):
    for item in lista:
        if item.get("id") == item_id:
            return item
    return None


def ler_opcao(prompt_msg, opcoes_validas):
    while True:
        escolha = input(prompt_msg).strip()
        if escolha in opcoes_validas:
            return escolha
        print(f"Opção inválida. Escolhe uma das opções: {', '.join(opcoes_validas)}.")


def ler_texto_obrigatorio(mensagem):
    while True:
        valor = input(mensagem).strip()
        if valor:
            return valor
        print("Este campo é obrigatório e não pode ficar vazio.")


def ler_inteiro_positivo(mensagem, permitir_zero=False):
    while True:
        entrada = input(mensagem).strip()
        try:
            numero = int(entrada)
            if permitir_zero and numero >= 0:
                return numero
            if not permitir_zero and numero > 0:
                return numero
            print("Introduz um número inteiro válido.")
        except ValueError:
            print("Entrada inválida. Digita apenas números inteiros.")


def ler_float_positivo(mensagem):
    while True:
        entrada = input(mensagem).strip().replace(",", ".")
        try:
            valor = float(entrada)
            if valor > 0:
                return round(valor, 2)
            print("O valor deve ser maior que zero.")
        except ValueError:
            print("Entrada inválida. Digita um valor numérico (ex.: 150.00).")


def ler_data_valida(mensagem):
    while True:
        data_str = input(mensagem).strip()
        try:
            datetime.strptime(data_str, "%d/%m/%Y")
            return data_str
        except ValueError:
            print("Data inválida. Usa o formato DD/MM/AAAA (ex.: 10/12/2026).")


def ler_hora_valida(mensagem):
    while True:
        hora_str = input(mensagem).strip()
        try:
            datetime.strptime(hora_str, "%H:%M")
            return hora_str
        except ValueError:
            print("Hora inválida. Usa o formato HH:MM (ex.: 14:30).")