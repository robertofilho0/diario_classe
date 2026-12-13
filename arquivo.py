import os

PASTA_PROJETO = os.path.dirname(os.path.abspath(__file__))
CAMINHO_ARQUIVO = os.path.join(PASTA_PROJETO, "diario.txt")
SEPARADOR = ";"
QUANTIDADE_CAMPOS = 7


def nota_para_texto(nota):
    if nota is None:
        return ""
    return str(nota)


def texto_para_nota(texto):
    if texto == "":
        return None
    return float(texto)


def salvar_dados(alunos):
    with open(CAMINHO_ARQUIVO, "w", encoding="utf-8") as arquivo:
        for matricula, aluno in alunos.items():
            notas_texto = [nota_para_texto(nota) for nota in aluno["notas"]]
            campos = [matricula, aluno["nome"]] + notas_texto + [str(aluno["faltas"])]
            arquivo.write(SEPARADOR.join(campos) + "\n")


def carregar_dados():
    alunos = {}

    if not os.path.exists(CAMINHO_ARQUIVO):
        return alunos

    with open(CAMINHO_ARQUIVO, "r", encoding="utf-8") as arquivo:
        for numero_linha, linha in enumerate(arquivo, start=1):
            linha = linha.strip()
            if linha == "":
                continue

            campos = linha.split(SEPARADOR)
            if len(campos) != QUANTIDADE_CAMPOS:
                print(f"Aviso: linha {numero_linha} do arquivo ignorada (formato inválido).")
                continue

            matricula = campos[0]
            nome = campos[1]
            try:
                notas = [texto_para_nota(texto) for texto in campos[2:6]]
                faltas = int(campos[6])
            except ValueError:
                print(f"Aviso: linha {numero_linha} do arquivo ignorada (valor inválido).")
                continue

            alunos[matricula] = {"nome": nome, "notas": notas, "faltas": faltas}

    return alunos
