"""Cadastro de visitantes e acompanhamento manual dos contatos."""

from datetime import timedelta

from programacao import eventos_na_data
from utils import (
    confirmar,
    formatar_data,
    ler_data,
    ler_texto_obrigatorio,
    proximo_id,
    selecionar_registro,
)


def cadastrar_visitante(dados):
    visitantes = dados["visitantes"]
    print("\n--- Cadastro de visitante ---")
    nome = ler_texto_obrigatorio("Nome: ")
    telefone = input("Telefone (opcional): ").strip()
    data_visita = ler_data("Data da visita (AAAA-MM-DD): ")
    autorizou_contato = confirmar("O visitante autorizou contato?") if telefone else False
    observacoes = input("Observações (opcional): ").strip()
    visitante = {
        "id": proximo_id(visitantes), "nome": nome, "telefone": telefone,
        "data_visita": data_visita, "autorizou_contato": autorizou_contato,
        "observacoes": observacoes, "contato_concluido": False,
    }
    visitantes.append(visitante)
    print(f"Visitante {nome} cadastrado. ID: {visitante['id']}")


def consultar_visitantes(dados):
    visitantes = dados["visitantes"]
    if not visitantes:
        print("Nenhum visitante cadastrado.")
        return
    for v in visitantes:
        status = "concluído" if v["contato_concluido"] else "pendente"
        print(
            f"ID: {v['id']} | {v['nome']} | Telefone: {v['telefone'] or 'não informado'} | "
            f"Visita: {formatar_data(v['data_visita'])} | Contato: {status}"
        )
        if v["observacoes"]:
            print(f"  Observações: {v['observacoes']}")


def alterar_visitante(dados):
    visitante = selecionar_registro(dados["visitantes"], "visitante")
    if visitante is None:
        return
    nome = input(f"Nome [{visitante['nome']}]: ").strip()
    telefone = input(f"Telefone [{visitante['telefone']}]: ").strip()
    if nome:
        visitante["nome"] = nome
    if telefone:
        visitante["telefone"] = telefone
        visitante["autorizou_contato"] = confirmar("O visitante autorizou contato?")
    elif confirmar("Remover o telefone cadastrado?"):
        visitante["telefone"] = ""
        visitante["autorizou_contato"] = False
    nova_data = ler_data(
        f"Nova data da visita [{visitante['data_visita'].isoformat()}] (Enter mantém): ",
        permitir_vazio=True,
    )
    if nova_data:
        visitante["data_visita"] = nova_data
        visitante["contato_concluido"] = False
    observacoes = input("Novas observações (Enter mantém): ").strip()
    if observacoes:
        visitante["observacoes"] = observacoes
    print("Visitante alterado com sucesso.")


def excluir_visitante(dados):
    visitantes = dados["visitantes"]
    visitante = selecionar_registro(visitantes, "visitante")
    if visitante and confirmar(f"Confirma excluir {visitante['nome']}?"):
        visitantes.remove(visitante)
        print("Visitante excluído.")


def contatos_pendentes(visitantes, eventos, hoje):
    pendentes = [
        v for v in visitantes
        if v["data_visita"] + timedelta(days=1) == hoje
        and not v["contato_concluido"]
        and v["telefone"]
        and v["autorizou_contato"]
    ]
    if not pendentes:
        print("Não há contatos autorizados pendentes para hoje.")
        return
    agenda = eventos_na_data(eventos, hoje)
    for visitante in pendentes:
        print(f"\nContato sugerido para {visitante['nome']} ({visitante['telefone']}):")
        mensagem = (
            f"Olá, {visitante['nome']}! Agradecemos sua visita. Você será sempre bem-vindo(a) à igreja."
        )
        if agenda:
            mensagem += " Confira a programação de hoje: " + "; ".join(
                f"{evento['nome']} às {evento['horario']} ({evento['local']})"
                for evento in agenda
            ) + "."
        else:
            mensagem += " Entre em contato conosco para saber mais sobre nossa programação."
        print(mensagem)
        print("(Sugestão para envio manual; o programa não envia mensagens.)")


def concluir_contato(visitantes):
    elegiveis = [v for v in visitantes if v["telefone"] and v["autorizou_contato"]]
    visitante = selecionar_registro(elegiveis, "visitante com contato autorizado")
    if visitante:
        visitante["contato_concluido"] = True
        print("Acompanhamento marcado como concluído.")
