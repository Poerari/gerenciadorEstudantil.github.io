import json

def salvar_arquivo(lista, nome_arquivo):
    with open(nome_arquivo, "w", encoding='utf-8') as f:
        json.dump(lista, f, indent=4)

def ler_arquivo(nome_arquivo):
    try:
        with open(nome_arquivo, "r", encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        return []
    
def incluir_registro(lista, campos, nome_arquivo):
    registro = {}
    for campo in campos:
        valor = input(f"Dígite {campo}:")
        if campo.lower().startswith("codigo"):
            valor = int(valor)
        registro[campo] = valor
        
        if any(item.get("Codigo") == registro.get("Codigo") for item in lista):
            print("Já existe um registro com esse código")
            return

    lista.append(registro)
    salvar_arquivo(lista, nome_arquivo)
    print("Registro feito com sucesso :) ")

def listar_estudante(lista):
    if lista:
      
        for i, item in enumerate(lista, start=1):
            print(f"{i}.{item}")
            print("Registro cadastrados.")
        else:
            print("Nenhum registro encontrado.")

def atualizar_registro(lista, campos, nome_arquivo):
    codigo = int(input("Qual é o código que deseja atualizar? "))
    for item in lista:
        if item.get("Codigo") == codigo:
            lista.remove(item)
            novo = {}
            for campo in campos:
                valor = input(f"Digite novo {campo}:")
                if campo.lower().startswith("codigo"):
                    valor = int(valor)
                novo[campo] = valor

            lista.append(novo)
            salvar_arquivo(lista, nome_arquivo)
            print("Estudante atualizado com sucesso.")
            return
    print(f"Não encontramos o código {codigo} na lista.")
    
def excluir_estudante(lista,nome_arquivo):
    codigo = int(input("Qual é o código que deseja excluir? "))
    for item in lista:
        if item.get("Codigo") == codigo:
            lista.remove(item)
            salvar_arquivo(lista, nome_arquivo)
            print("Registro removido com sucesso.")
            return
    print(f"Não encontramos o código {codigo} na lista.")
    
def opcao_secundaria(tipo, lista, campos, nome_arquivo):
    while True:
        print(f"----- MENU DE OPÇÕES {tipo.upper()} -----")
        print("1 - Incluir")
        print("2 - Listar")
        print("3 - Atualizar")
        print("4 - Excluir")
        print("5 - Voltar ao menu principal")

        opcao = input("Digite uma opção válida: ")
        if opcao == "1":
            incluir_registro(lista, campos, nome_arquivo)
        elif opcao == "2":
            listar_estudante(lista)
        elif opcao == "3":
            atualizar_registro(lista, campos, nome_arquivo)
        elif opcao == "4":
            excluir_estudante(lista, nome_arquivo)
        elif opcao == "5":
            break
        else:
            print("Você escolheu uma opção inválida.") 
    
def incluir_turma(lista_turmas, lista_prof, lista_disc):
    codigo = int(input("Código da turma:"))
    cod_prof = int(input("Código do professor:"))
    cod_disc = int(input("Código da disciplina:"))

    if not any(p["Codigo"] == cod_prof for p in lista_prof):
        print ("Professor não encontrado.")
        return
    if not any(d["Codigo"] == cod_disc for d in lista_disc):
        print ("Disciplina não encontrada.")
        return
    
    #VENDO SE TEM MAIS DE UMA TURMA 
    if any (t["Codigo"] == codigo for t in lista_turmas):
        print("Turma encontrada (Já existe)")
        return
    
    turma = {"Codigo": codigo, "Professor": cod_prof, "Disciplinas": cod_disc}
    lista_turmas.append(turma)
    salvar_arquivo(lista_turmas, "Turmas.json")
    print("Turma crianda!")
    
def incluir_matricula(lista_mat, lista_est, lista_tur):
    cod_turma = int(input("Código da turma:"))
    cod_est = int(input("Código do estudante:"))
    
    if not any(t["Codigo"] == cod_turma for t in lista_tur):
        print ("Turma não encontrado.")
        return
    if not any(e["Codigo"] == cod_est for e in lista_est):
        print ("Estudante não encontrada.")
        return
    
    #VENDO SE TEM MAIS DE UMA MATRICULA
    if any(m["Turma"] == cod_turma and m["Estudante"] == cod_est for m in lista_mat):        print("O estudante já está cadastrado nesse turma")
    return
    
    matricula = {"Turma": cod_turma, "Estudante": cod_est}
    lista_mat.append(matricula)
    salvar_arquivo(lista_mat, "matriculas.json")
    print("Matricula realizada!") 

#LISTAS CARREGADAS
estudantes = ler_arquivo("Estudantes.json")
professores = ler_arquivo("Professores.json")
disciplinas = ler_arquivo("Disciplinas.json")
turmas = ler_arquivo("Turmas.json")
matriculas = ler_arquivo("Matriculas.json")


def opcao_principal():
    while True:
            print("------- BEM-VINDO AO MENU -------")
            print("1 - Estudante")
            print("2 - Professores")
            print("3 - Disciplinas")
            print("4 - Turmas")
            print("5 - Matrículas")
            print("0 - Sair")
            opcao = input("Informe a opção desejada: ")

            if opcao == "1":
                opcao_secundaria("Estudantes", estudantes, ["Codigo", "Nome", "CPF"], "estudantes.json")
            elif opcao == "2":
                opcao_secundaria("Professores", professores, ["Codigo do professor", "Nome do professor", "CPF do professor"], "professores.json")
            elif opcao == "3":
                opcao_secundaria("Disciplinas", disciplinas, ["Codigo da disciplina", "Nome da disciplina"], "disciplinas.json")
            elif opcao == "4":
                incluir_turma(turmas, professores, disciplinas)
            elif opcao == "5":
                incluir_matricula(matriculas, estudantes, turmas)
            elif opcao == "0":
                print("Terminando o programa, tchau.")
                break
            else:
                print("Opção invalida!")

opcao_principal()









