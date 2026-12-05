"""Cadastro de visitantes e acompanhamento manual dos contatos."""

from datetime import timedelta

from programacao import proximos_eventos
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
    print("\n--- Cadastro de visitante ---\n")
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
    print(f"\nVisitante {nome} cadastrado. ID: {visitante['id']}\n")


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
    print("\nDados do visitante alterado com sucesso.\n")


def excluir_visitante(dados):
    visitantes = dados["visitantes"]
    visitante = selecionar_registro(visitantes, "visitante")
    if visitante and confirmar(f"Confirma a exclusão de {visitante['nome']}?"):
        visitantes.remove(visitante)
        print("\nVisitante excluído.\n")


def contatos_pendentes(visitantes, eventos, hoje):
    pendentes = []
    for visitante in visitantes:
        data_prevista = visitante["data_visita"] + timedelta(days=1)
        if (
            data_prevista <= hoje
            and not visitante["contato_concluido"]
            and visitante["telefone"]
            and visitante["autorizou_contato"]
        ):
            pendentes.append((visitante, data_prevista))

    pendentes.sort(key=lambda item: item[1])
    if not pendentes:
        print("\nNão há contatos autorizados pendentes ou atrasados.\n")
        return

    agenda = proximos_eventos(eventos, hoje)
    for visitante, data_prevista in pendentes:
        print(f"\nContato sugerido para {visitante['nome']} ({visitante['telefone']}):")
        if data_prevista < hoje:
            dias_atraso = (hoje - data_prevista).days
            print(f"Contato previsto para {formatar_data(data_prevista)} (atrasado há {dias_atraso} dia(s)).")
        else:
            print(f"Contato previsto para hoje ({formatar_data(data_prevista)}).")

        mensagem = (
            f"Olá, {visitante['nome']}! Agradecemos sua visita. "
            "Você será sempre bem-vindo(a) à igreja."
        )
        if agenda:
            mensagem += " Confira os próximos eventos da igreja: "
            detalhes = []
            for evento, data_evento in agenda:
                detalhe = f"{evento['nome']}"
                if data_evento:
                    detalhe += f" em {formatar_data(data_evento)}"
                elif evento["frequencia_personalizada"]:
                    detalhe += (
                        f" (recorrência: {evento['frequencia_personalizada']}; "
                        "próxima data a confirmar)"
                    )
                detalhe += f" às {evento['horario']} ({evento['local']})"
                detalhes.append(detalhe)
            mensagem += "; ".join(detalhes) + "."
        else:
            mensagem += " No momento, não há eventos cadastrados para os próximos 90 dias."
        print(mensagem)
        print("(Sugestão para envio manual; o programa não envia mensagens.)")

def concluir_contato(visitantes):
    elegiveis = [v for v in visitantes if v["telefone"] and v["autorizou_contato"]]
    visitante = selecionar_registro(elegiveis, "visitante com contato autorizado")
    if visitante:
        visitante["contato_concluido"] = True
        print("\nAcompanhamento marcado como concluído.\n")


