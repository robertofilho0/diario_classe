from alunos import calcular_media, obter_situacao, LIMITE_FALTAS

NOTA_MINIMA = 0.0
NOTA_MAXIMA = 10.0
LINHA = "-" * 78


def ler_texto(mensagem):
    while True:
        texto = input(mensagem).strip()
        if texto == "":
            print("O campo não pode ficar vazio.")
        elif ";" in texto:
            print("O caractere ';' não é permitido.")
        else:
            return texto


def ler_matricula():
    while True:
        matricula = input("Matrícula: ").strip()
        if matricula.isdigit():
            return matricula
        print("A matrícula deve conter apenas números.")


def ler_nota(numero_nota):
    while True:
        texto = input(f"Nota {numero_nota} (0 a 10): ").strip().replace(",", ".")
        try:
            nota = float(texto)
        except ValueError:
            print("Digite um número válido.")
            continue

        if NOTA_MINIMA <= nota <= NOTA_MAXIMA:
            return nota
        print("A nota deve estar entre 0 e 10.")


def ler_inteiro_positivo(mensagem):
    while True:
        texto = input(mensagem).strip()
        if texto.isdigit() and int(texto) > 0:
            return int(texto)
        print("Digite um número inteiro maior que zero.")


def confirmar(mensagem):
    resposta = input(f"{mensagem} (S/N): ").strip().upper()
    return resposta == "S"


def formatar_nota(nota):
    if nota is None:
        return "-"
    return f"{nota:.1f}"


def exibir_menu():
    print()
    print("=" * 40)
    print("     DIÁRIO DE CLASSE - NOTAS E FALTAS")
    print("=" * 40)
    print(" 1 - Adicionar aluno")
    print(" 2 - Remover aluno")
    print(" 3 - Inserir nota 1")
    print(" 4 - Inserir nota 2")
    print(" 5 - Inserir nota 3")
    print(" 6 - Inserir nota 4")
    print(" 7 - Adicionar falta")
    print(" 8 - Listar alunos (ordem alfabética)")
    print(" 9 - Média anual")
    print("10 - Listar alunos reprovados")
    print("11 - Listar alunos em recuperação")
    print(" 0 - Sair")
    print("=" * 40)


def exibir_lista_alunos(lista):
    if not lista:
        print("Nenhum aluno cadastrado.")
        return

    print(LINHA)
    print(f"{'MATRÍCULA':<12}{'NOME':<40}{'FALTAS':>8}")
    print(LINHA)
    for matricula, aluno in lista:
        print(f"{matricula:<12}{aluno['nome']:<40}{aluno['faltas']:>8}")
    print(LINHA)
    print(f"Total: {len(lista)} aluno(s)")


def exibir_boletim(lista, titulo):
    print(f"\n>>> {titulo}")
    if not lista:
        print("Nenhum aluno encontrado.")
        return

    print(LINHA)
    print(f"{'MATRÍCULA':<11}{'NOME':<22}{'N1':>5}{'N2':>5}{'N3':>5}{'N4':>5}"
          f"{'MÉDIA':>7}{'FALTAS':>7}  SITUAÇÃO")
    print(LINHA)
    for matricula, aluno in lista:
        notas = [formatar_nota(nota) for nota in aluno["notas"]]
        media = formatar_nota(calcular_media(aluno))
        nome = aluno["nome"][:21]
        print(f"{matricula:<11}{nome:<22}{notas[0]:>5}{notas[1]:>5}{notas[2]:>5}"
              f"{notas[3]:>5}{media:>7}{aluno['faltas']:>7}  {obter_situacao(aluno)}")
    print(LINHA)
    print(f"Total: {len(lista)} aluno(s) | Limite de faltas: {LIMITE_FALTAS}")
