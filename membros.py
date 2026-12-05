"""Cadastro e manutenção dos membros e de ministérios."""

from utils import confirmar, ler_texto_obrigatorio, proximo_id, selecionar_registro, ler_opcao


def cadastrar_membro(dados):
    membros = dados["membros"]
    print("\n--- Cadastro de membro ---")
    nome = ler_texto_obrigatorio("Nome: ")
    telefone = ler_texto_obrigatorio("Telefone: ")
    ministerios = []
    while True:
        ministerio = ler_texto_obrigatorio("Nome do ministério: ")
        funcao = input("Função nesse ministério (ex.: líder, ajudante): ").strip()
        ministerios.append({"nome": ministerio, "funcao": funcao or "Participante"})
        if not confirmar("Deseja adicionar outro ministério?"):
            break
    membro = {
        "id": proximo_id(membros), "nome": nome, "telefone": telefone,
        "ministerios": ministerios, "situacao": "ativo",
    }
    membros.append(membro)
    print(f"\nMembro {nome} cadastrado com sucesso. ID: {membro['id']}\n")


def consultar_membros(dados):
    membros = dados["membros"]
    if not membros:
        print("\nNenhum membro cadastrado.\n")
        return
    filtro = ler_opcao("Exibir (1) ativos, (2) inativos ou (3) todos? ", {"1", "2", "3"})
    situacao = {"1": "ativo", "2": "inativo", "3": None}[filtro]
    encontrados = [m for m in membros if situacao is None or m["situacao"] == situacao]
    if not encontrados:
        print("\nNenhum membro encontrado para esse filtro.\n")
    for membro in encontrados:
        print(f"\nID: {membro['id']} | {membro['nome']} | {membro['telefone']} | {membro['situacao']}")
        for vinculo in membro["ministerios"]:
            print(f"  - {vinculo['nome']}: {vinculo['funcao']}")


def alterar_membro(dados):
    membro = selecionar_registro(dados["membros"], "membro")
    if membro is None:
        return
    nome = input(f"Nome [{membro['nome']}]: ").strip()
    telefone = input(f"Telefone [{membro['telefone']}]: ").strip()
    if nome:
        membro["nome"] = nome
    if telefone:
        membro["telefone"] = telefone
    print("Ministérios atuais:")
    for vinculo in membro["ministerios"]:
        print(f"- {vinculo['nome']}: {vinculo['funcao']}")
    if confirmar("Deseja substituir a lista de ministérios?"):
        novos = []
        while True:
            ministerio = ler_texto_obrigatorio("Nome do ministério: ")
            funcao = input("Função: ").strip() or "Participante"
            novos.append({"nome": ministerio, "funcao": funcao})
            if not confirmar("Adicionar outro ministério?"):
                break
        membro["ministerios"] = novos
    membro["situacao"] = "inativo" if confirmar("Marcar membro como inativo?") else "ativo"
    print("\nMembro alterado com sucesso.\n")


def excluir_membro(dados):
    membros = dados["membros"]
    membro = selecionar_registro(membros, "membro")
    if membro and confirmar(f"Confirma excluir {membro['nome']}?"):
        membros.remove(membro)
        print("\nMembro excluído.\n")
