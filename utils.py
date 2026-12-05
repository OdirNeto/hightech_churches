"""Funções que serão usadas em todas as outras. Funções genéricas"""

from datetime import date


def ler_opcao(mensagem, opcoes_validas):
    opcoes_validas = {opcao.lower() for opcao in opcoes_validas}

    while True:
        valor = input(mensagem).strip().lower()
        if valor in opcoes_validas:
            return valor
        print("Opção inválida. Favor digitar uma das opções listadas acima.")


def ler_texto_obrigatorio(mensagem):
    while True:
        valor = input(mensagem).strip()
        if valor:
            return valor
        print("Campo obrigatório.")


def ler_data(mensagem, permitir_vazio=False):
    while True:
        valor = input(mensagem).strip()
        if permitir_vazio and not valor:
            return None
        try:
            return date.fromisoformat(valor)
        except ValueError:
            print("Data inválida. Favor usar o formato américano AAAA-MM-DD (ex.: 2026-12-01).")


def confirmar(mensagem):
    return ler_opcao(f"{mensagem} (s/n): ", {"s", "n"}) == "s"


def formatar_data(valor):
    return valor.strftime("%d/%m/%Y") if valor else "Não informado"


def localizar_por_id(registros, identificador):
    return next((item for item in registros if item["id"] == identificador), None)


def proximo_id(registros):
    ids_numericos = [int(item["id"]) for item in registros if item["id"].isdigit()]
    return str(max(ids_numericos, default=0) + 1)


def selecionar_registro(registros, descricao):
    if not registros:
        print(f"Nenhum(a) {descricao} cadastrado.")
        return None
    for item in registros:
        print(f"ID {item['id']} - {item['nome']}")
    identificador = ler_texto_obrigatorio("Digite o ID: ")
    registro = localizar_por_id(registros, identificador)
    if registro is None:
        print("ID não encontrado.")
    return registro
