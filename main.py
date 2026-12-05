"""Inicio do sistema HighTech Churches"""

from datetime import date

from membros import cadastrar_membro, consultar_membros, excluir_membro, alterar_membro
from programacao import (
    cadastrar_evento,
    consultar_eventos,
    alterar_evento,
    excluir_evento,
)
from utils import ler_opcao
from visitantes import (
    cadastrar_visitante,
    consultar_visitantes,
    alterar_visitante,
    excluir_visitante,
    contatos_pendentes,
    concluir_contato,
)


def menu_crud(titulo, opcoes, funcoes, dados):
    while True:
        print(f"\n=== {titulo.upper()} ===\n")
        for numero, descricao in opcoes:
            print(f"{numero}. {descricao}")
        print("0. Voltar")
        escolha = ler_opcao("Escolha uma opção: ", {str(n) for n, _ in opcoes} | {"0"})
        if escolha == "0":
            return
        funcoes[escolha](dados)


def menu_membros(dados):
    menu_crud(
        "Gerenciar membros",
        [("1", "Cadastrar membro"), ("2", "Consultar membros"),
         ("3", "Alterar membro"), ("4", "Excluir membro")],
        {"1": cadastrar_membro, "2": consultar_membros,
         "3": alterar_membro, "4": excluir_membro},
        dados,
    )


def menu_visitantes(dados):
    menu_crud(
        "Gerenciar visitantes",
        [("1", "Cadastrar visitante"), ("2", "Consultar visitantes"),
         ("3", "Alterar visitante"), ("4", "Excluir visitante")],
        {"1": cadastrar_visitante, "2": consultar_visitantes,
         "3": alterar_visitante, "4": excluir_visitante},
        dados,
    )


def menu_programacao(dados):
    menu_crud(
        "Gerenciar programação",
        [("1", "Cadastrar evento"), ("2", "Consultar eventos"),
         ("3", "Alterar evento"), ("4", "Excluir evento")],
        {"1": cadastrar_evento, "2": consultar_eventos,
         "3": alterar_evento, "4": excluir_evento},
        dados,
    )


def menu_acompanhamento(visitantes, eventos):
    while True:
        print("\n=== ACOMPANHAMENTO DE VISITANTES ===\n")
        print("1. Ver contatos pendentes ou atrasados")
        print("2. Marcar contato como concluído")
        print("0. Voltar")
        escolha = ler_opcao("Escolha uma opção: ", {"0", "1", "2"})
        if escolha == "0":
            return
        if escolha == "1":
            contatos_pendentes(visitantes, eventos, date.today())
        else:
            concluir_contato(visitantes)


def main():
    # Os dados ficam apenas aqui nessas listas e é perdido quando encerra o programa.
    dados = {
        "membros": [],
        "visitantes": [],
        "eventos": [],
    }
    while True:
        print("""
        === HIGH TECH CHURCHES ===

        1. Gerenciar membros
        2. Gerenciar visitantes
        3. Gerenciar programações
        4. Acompanhamento de visitantes
        0. Sair
        """)
        escolha = ler_opcao("        Escolha uma opção: ", {"0", "1", "2", "3", "4"})
        if escolha == "0":
            print("\nObrigado por usar nosso sistema. Até logo!\n")
            break
        if escolha == "1":
            menu_membros(dados)
        elif escolha == "2":
            menu_visitantes(dados)
        elif escolha == "3":
            menu_programacao(dados)
        else:
            menu_acompanhamento(dados["visitantes"], dados["eventos"])


if __name__ == "__main__":
    main()
