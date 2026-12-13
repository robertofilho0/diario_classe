import alunos as diario
import interface
from arquivo import carregar_dados, salvar_dados


def opcao_adicionar_aluno(alunos):
    print("\n--- Adicionar aluno ---")
    matricula = interface.ler_matricula()
    if matricula in alunos:
        print("Já existe um aluno com essa matrícula.")
        return

    nome = interface.ler_texto("Nome: ")
    diario.adicionar_aluno(alunos, matricula, nome)
    salvar_dados(alunos)
    print(f"Aluno {nome} adicionado com sucesso!")


def opcao_remover_aluno(alunos):
    print("\n--- Remover aluno ---")
    matricula = interface.ler_matricula()
    if matricula not in alunos:
        print("Aluno não encontrado.")
        return

    nome = alunos[matricula]["nome"]
    if interface.confirmar(f"Confirma a remoção de {nome}?"):
        diario.remover_aluno(alunos, matricula)
        salvar_dados(alunos)
        print("Aluno removido com sucesso!")
    else:
        print("Remoção cancelada.")


def opcao_inserir_nota(alunos, numero_nota):
    print(f"\n--- Inserir nota {numero_nota} ---")
    matricula = interface.ler_matricula()
    if matricula not in alunos:
        print("Aluno não encontrado.")
        return

    aluno = alunos[matricula]
    nota_atual = aluno["notas"][numero_nota - 1]
    print(f"Aluno: {aluno['nome']}")
    if nota_atual is not None:
        print(f"Nota {numero_nota} atual: {nota_atual:.1f} (será substituída)")

    nota = interface.ler_nota(numero_nota)
    diario.inserir_nota(alunos, matricula, numero_nota, nota)
    salvar_dados(alunos)
    print("Nota registrada com sucesso!")


def opcao_adicionar_falta(alunos):
    print("\n--- Adicionar falta ---")
    matricula = interface.ler_matricula()
    if matricula not in alunos:
        print("Aluno não encontrado.")
        return

    quantidade = interface.ler_inteiro_positivo("Quantidade de faltas: ")
    diario.adicionar_falta(alunos, matricula, quantidade)
    salvar_dados(alunos)

    aluno = alunos[matricula]
    print(f"Faltas registradas. Total de {aluno['nome']}: {aluno['faltas']}")
    if aluno["faltas"] > diario.LIMITE_FALTAS:
        print("Atenção: o aluno ultrapassou o limite de faltas!")


def opcao_listar_alunos(alunos):
    print("\n--- Alunos em ordem alfabética ---")
    interface.exibir_lista_alunos(diario.ordenar_por_nome(alunos))


def opcao_media_anual(alunos):
    interface.exibir_boletim(diario.ordenar_por_nome(alunos), "MÉDIA ANUAL")


def opcao_listar_reprovados(alunos):
    lista = diario.filtrar_por_situacao(alunos, diario.SITUACOES_REPROVADO)
    interface.exibir_boletim(lista, "ALUNOS REPROVADOS")


def opcao_listar_recuperacao(alunos):
    lista = diario.filtrar_por_situacao(alunos, diario.SITUACOES_RECUPERACAO)
    interface.exibir_boletim(lista, "ALUNOS EM RECUPERAÇÃO")


def main():
    alunos = carregar_dados()
    print(f"{len(alunos)} aluno(s) carregado(s) do arquivo.")

    while True:
        interface.exibir_menu()
        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            opcao_adicionar_aluno(alunos)
        elif opcao == "2":
            opcao_remover_aluno(alunos)
        elif opcao in ("3", "4", "5", "6"):
            numero_nota = int(opcao) - 2
            opcao_inserir_nota(alunos, numero_nota)
        elif opcao == "7":
            opcao_adicionar_falta(alunos)
        elif opcao == "8":
            opcao_listar_alunos(alunos)
        elif opcao == "9":
            opcao_media_anual(alunos)
        elif opcao == "10":
            opcao_listar_reprovados(alunos)
        elif opcao == "11":
            opcao_listar_recuperacao(alunos)
        elif opcao == "0":
            salvar_dados(alunos)
            print("Dados salvos. Até logo!")
            break
        else:
            print("Opção inválida! Tente novamente.")


if __name__ == "__main__":
    main()
