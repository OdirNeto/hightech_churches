"""Cadastro de eventos únicos e recorrentes."""

import calendar
from datetime import timedelta

from utils import (
    confirmar,
    formatar_data,
    ler_data,
    ler_opcao,
    ler_texto_obrigatorio,
    proximo_id,
    selecionar_registro,
)

FREQUENCIAS = {"1": "diária", "2": "semanal", "3": "quinzenal", "4": "mensal", "5": "outra"}


def ler_evento(eventos, existente=None):
    atual = existente or {}
    nome = ler_texto_obrigatorio(f"Nome do evento [{atual.get('nome', '')}]: ") if not existente else input(f"Nome [{atual['nome']}]: ").strip() or atual["nome"]
    if existente:
        data_inicio = ler_data(f"Data inicial [{atual['data_inicio'].isoformat()}] (Enter mantém): ", permitir_vazio=True) or atual["data_inicio"]
        horario = input(f"Horário [{atual['horario']}]: ").strip() or atual["horario"]
        local = input(f"Local [{atual['local']}]: ").strip() or atual["local"]
        descricao = input(f"Descrição [{atual['descricao']}]: ").strip() or atual["descricao"]
        tipo = ler_opcao("Evento (1) único ou (2) repetido? ", {"1", "2"})
    else:
        data_inicio = ler_data("Data inicial (AAAA-MM-DD): ")
        horario = ler_texto_obrigatorio("Horário: ")
        local = ler_texto_obrigatorio("Local: ")
        descricao = input("Descrição (opcional): ").strip()
        tipo = ler_opcao("Evento (1) único ou (2) repetido? ", {"1", "2"})
    evento = {
        "id": atual.get("id", proximo_id(eventos)), "nome": nome,
        "data_inicio": data_inicio, "horario": horario, "local": local,
        "descricao": descricao, "repetido": tipo == "2",
        "frequencia": None, "frequencia_personalizada": "", "data_fim": None,
    }
    if evento["repetido"]:
        if existente and atual.get("repetido"):
            usar_mesma = confirmar("Manter frequência atual?")
        else:
            usar_mesma = False
        if usar_mesma:
            evento["frequencia"] = atual["frequencia"]
            evento["frequencia_personalizada"] = atual["frequencia_personalizada"]
            evento["data_fim"] = atual["data_fim"]
        else:
            escolha = ler_opcao(
                "Frequência: 1 diária, 2 semanal, 3 quinzenal, 4 mensal, 5 outra: ",
                set(FREQUENCIAS),
            )
            evento["frequencia"] = FREQUENCIAS[escolha]
            if escolha == "5":
                evento["frequencia_personalizada"] = ler_texto_obrigatorio("Descreva a frequência: ")
            fim = ler_data("Data final da repetição (Enter para sem data final): ", permitir_vazio=True)
            evento["data_fim"] = fim
    return evento


def cadastrar_evento(dados):
    evento = ler_evento(dados["eventos"])
    dados["eventos"].append(evento)
    print(f"\nEvento {evento['nome']} cadastrado com sucesso. ID: {evento['id']}\n")


def consultar_eventos(dados):
    eventos = dados["eventos"]
    if not eventos:
        print("\nNenhum evento cadastrado.\n")
        return
    for evento in sorted(eventos, key=lambda item: item["data_inicio"]):
        if evento["repetido"]:
            repeticao = evento["frequencia_personalizada"] or evento["frequencia"]
            tipo = f"Repetido: {repeticao}"
            if evento["data_fim"]:
                tipo += f" até {formatar_data(evento['data_fim'])}"
        else:
            tipo = "Único"
        print(
            f"ID: {evento['id']} | {evento['nome']} | início: {formatar_data(evento['data_inicio'])} | "
            f"{evento['horario']} | {evento['local']} | {tipo}"
        )
        if evento["descricao"]:
            print(f"  {evento['descricao']}")


def alterar_evento(dados):
    evento = selecionar_registro(dados["eventos"], "evento")
    if evento:
        atualizado = ler_evento(dados["eventos"], evento)
        evento.update(atualizado)
        print("\nEvento alterado com sucesso.\n")


def excluir_evento(dados):
    eventos = dados["eventos"]
    evento = selecionar_registro(eventos, "evento")
    if evento and confirmar(f"Confirma excluir {evento['nome']}?"):
        eventos.remove(evento)
        print("\nEvento excluído.\n")


def _somar_meses(data, quantidade):
    mes_indexado = data.month - 1 + quantidade
    ano = data.year + mes_indexado // 12
    mes = mes_indexado % 12 + 1
    dia = min(data.day, calendar.monthrange(ano, mes)[1])
    return data.replace(year=ano, month=mes, day=dia)


def evento_ocorre_em(evento, dia):
    inicio = evento["data_inicio"]
    fim = evento["data_fim"]
    if dia < inicio or (fim and dia > fim):
        return False
    if dia == inicio:
        return True
    if not evento["repetido"]:
        return False
    diferenca = (dia - inicio).days
    frequencia = evento["frequencia"]
    if frequencia == "diária":
        return True
    if frequencia == "semanal":
        return diferenca % 7 == 0
    if frequencia == "quinzenal":
        return diferenca % 14 == 0
    if frequencia == "mensal":
        meses = (dia.year - inicio.year) * 12 + dia.month - inicio.month
        return meses >= 0 and _somar_meses(inicio, meses) == dia
    # Frequências personalizadas são exibidas no cadastro, mas não sao calculadas automaticamente.
    return False


def eventos_na_data(eventos, dia):
    return [evento for evento in eventos if evento_ocorre_em(evento, dia)]


def proximos_eventos(eventos, a_partir_de, limite=5, horizonte_dias=90):
    """Retorna até cinco eventos próximos dentro dos próximos 90 dias.

    Cada item tem 2 (evento, data_da_ocorrencia). Pra recorrências
    personalizadas o sistema não consegue
    calcular automaticamente a descrição em texto.
    """
    proximos = []
    ultimo_dia = a_partir_de + timedelta(days=horizonte_dias)

    for evento in eventos:
        if evento["repetido"] and evento["frequencia"] == "outra":
            fim = evento["data_fim"]
            if fim and fim < a_partir_de:
                continue
            if evento["data_inicio"] > ultimo_dia:
                continue
            data_prevista = evento["data_inicio"] if evento["data_inicio"] >= a_partir_de else None
            proximos.append((evento, data_prevista))
            continue

        dia = a_partir_de
        while dia <= ultimo_dia:
            if evento_ocorre_em(evento, dia):
                proximos.append((evento, dia))
                break
            dia += timedelta(days=1)

    proximos.sort(key=lambda item: item[1] or (ultimo_dia + timedelta(days=1)))
    return proximos[:limite]
