QUANTIDADE_NOTAS = 4
MEDIA_APROVACAO = 7.0
MEDIA_RECUPERACAO = 4.0
LIMITE_FALTAS = 15

SITUACOES_REPROVADO = ("Reprovado por nota", "Reprovado por falta")
SITUACOES_RECUPERACAO = ("Recuperação",)


def criar_aluno(nome):
    return {"nome": nome, "notas": [None] * QUANTIDADE_NOTAS, "faltas": 0}


def adicionar_aluno(alunos, matricula, nome):
    if matricula in alunos:
        return False
    alunos[matricula] = criar_aluno(nome)
    return True


def remover_aluno(alunos, matricula):
    if matricula not in alunos:
        return False
    del alunos[matricula]
    return True


def inserir_nota(alunos, matricula, numero_nota, nota):
    if matricula not in alunos:
        return False
    alunos[matricula]["notas"][numero_nota - 1] = nota
    return True


def adicionar_falta(alunos, matricula, quantidade):
    if matricula not in alunos:
        return False
    alunos[matricula]["faltas"] += quantidade
    return True


def possui_todas_notas(aluno):
    return None not in aluno["notas"]


def calcular_media(aluno):
    if not possui_todas_notas(aluno):
        return None
    return sum(aluno["notas"]) / QUANTIDADE_NOTAS


def obter_situacao(aluno):
    if aluno["faltas"] > LIMITE_FALTAS:
        return "Reprovado por falta"

    media = calcular_media(aluno)
    if media is None:
        return "Notas pendentes"
    if media >= MEDIA_APROVACAO:
        return "Aprovado"
    if media >= MEDIA_RECUPERACAO:
        return "Recuperação"
    return "Reprovado por nota"


def ordenar_por_nome(alunos):
    return sorted(alunos.items(), key=lambda item: item[1]["nome"].lower())


def filtrar_por_situacao(alunos, situacoes):
    filtrados = []
    for matricula, aluno in ordenar_por_nome(alunos):
        if obter_situacao(aluno) in situacoes:
            filtrados.append((matricula, aluno))
    return filtrados
