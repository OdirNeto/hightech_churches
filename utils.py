"""Funções auxiliares para entrada e validação de dados."""

from datetime import date


def ler_opcao(mensagem, opcoes_validas):
    while True:
        valor = input(mensagem).strip()
        if valor in opcoes_validas:
            return valor
        print("Opção inválida. Favor digitar uma das opções listadas acima.")


def ler_texto_obrigatorio(mensagem):
    while True:
        valor = input(mensagem).strip()
        if valor:
            return valor
        print("Este campo é obrigatório.")


def ler_data(mensagem, permitir_vazio=False):
    while True:
        valor = input(mensagem).strip()
        if permitir_vazio and not valor:
            return None
        try:
            return date.fromisoformat(valor)
        except ValueError:
            print("Data inválida. Use o formato AAAA-MM-DD (ex.: 2026-12-04).")


def confirmar(mensagem):
    return ler_opcao(f"{mensagem} (s/n): ", {"s", "n"}).lower() == "s"


def formatar_data(valor):
    return valor.strftime("%d/%m/%Y") if valor else "Não informada"


def localizar_por_id(registros, identificador):
    return next((item for item in registros if item["id"] == identificador), None)


def proximo_id(registros):
    ids_numericos = [int(item["id"]) for item in registros if item["id"].isdigit()]
    return str(max(ids_numericos, default=0) + 1)


def selecionar_registro(registros, descricao):
    if not registros:
        print(f"Nenhum(a) {descricao} cadastrado(a).")
        return None
    for item in registros:
        print(f"ID {item['id']} - {item['nome']}")
    identificador = ler_texto_obrigatorio("Digite o ID: ")
    registro = localizar_por_id(registros, identificador)
    if registro is None:
        print("ID não encontrado.")
    return registro
