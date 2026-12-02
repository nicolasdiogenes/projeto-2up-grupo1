PRECO_INTEIRA = 32.00          # valor da sua variante
CAPACIDADE = 50                # valor da sua variante
CLASSIFICACOES_VALIDAS = (0, 10, 12, 14, 16, 18)   # 0 = Livre

filmes = [
    {"codigo": 101, "titulo": "Maré Alta no Capibaribe", "genero": "Drama",
     "classificacao": 12, "duracao": 110, "sessoes": ("14:00", "19:00"),
     "ocupados": {"14:00": set(), "19:00": set()}},
    {"codigo": 102, "titulo": "Robôs do Sertão", "genero": "Ficção científica",
     "classificacao": 10, "duracao": 95, "sessoes": ("15:30", "18:00", "20:30"),
     "ocupados": {"15:30": set(), "18:00": set(), "20:30": set()}},
    {"codigo": 103, "titulo": "O Segredo do Casarão", "genero": "Terror",
     "classificacao": 16, "duracao": 102, "sessoes": ("21:00",),
     "ocupados": {"21:00": set()}},
    {"codigo": 104, "titulo": "Frevo no Pé", "genero": "Comédia",
     "classificacao": 0, "duracao": 88, "sessoes": ("13:00", "16:00"),
     "ocupados": {"13:00": set(), "16:00": set()}},
     {"codigo": 105, "titulo": "O dilema dos apps", "genero": "Documentário", 
      "classificacao": 12, "duracao": 97, "sessoes": ("13:00", "15:30"),
      "ocupados": {"13:00": set(), "15:30": set()}},
]

vendas = []   # cada venda será um dictionary

promocional = None 

#Responsável: Nicolas Diogenes
def exibir_menu(): 
    print("===== CINERECIFE =====\n 1 - Listar filmes em cartaz\n 2 - Cadastrar filme\n 3 - Remover filme \n 4 - Buscar gênero\n 5 - Vender ingresso\n 6 - Cancelar venda \n 7 - Relatório da bilheteria\n 0 - Sair")


#Responsável: Laura Rezende
def listar_filmes(filmes):
    print("\n ===== FILMES EM CARTAZ =====")
    for filme in sorted(filmes, key=lambda f: f["titulo"].upper()):
        horas = filme["duracao"] // 60
        minutos = filme["duracao"] % 60
        if filme ["classificacao"] == 0:
            classificacao = "Livre"
        else:
            classificacao = f"{filme['classificacao']} anos"

        print(f"{filme['codigo']} - {filme['titulo']} | {filme['genero']} | {classificacao} | {horas}h{minutos:02d}min")
            
        for sessao in filme ["sessoes"]:
            livres = CAPACIDADE - len(filme["ocupados"][sessao])
            print(f"  {sessao}: {livres} assentos livres")

#Responsável: Laura Rezende
def filmes_por_genero(filmes, generos):
    busca = generos.strip().upper()
    return list(filter(lambda f: f["genero"].upper() == busca, filmes))

#Responsável: Laura Rezende
def cancelar_venda(filmes, vendas):
    print("\n ===== CANCELAR VENDA =====")
    id_venda = ler_inteiro("ID da venda: ", 1, 999999999)

    venda = None
    for i in range(len(vendas)):
        if vendas[i]["id"] == id_venda:
            venda = vendas[i]
            break

    if venda is None:
        print("Venda não localizada.")
        return

    filme = buscar_filme(filmes, venda["codigo_filme"])
    if filme is not None:
        filme["ocupados"][venda["sessao"]].discard(venda["assento"])

    vendas.remove(venda)
    print(f"Venda {id_venda} cancelada. Assento {venda['assento']} liberado.")
    print(f"Valor a devolver: R$ {venda['valor']:.2f}")

#Responsável: Laura Rezende

def remover_filme(filmes):
    print("\n===== REMOVER FILME =====")
    codigo = ler_inteiro("Código do filme: ", 1, 999999)
    filme = buscar_filme(filmes, codigo)

    if filme is None:
        print("Filme não encontrado.")
        return

    for sessao in filme["sessoes"]:
        if len(filme["ocupados"][sessao]) > 0:
            print("Não é possível remover: já existem ingressos vendidos.")
            return

    filmes.remove(filme)
    print("Filme removido com sucesso.")


    




#Responsável: Nicolas Diogenes
def buscar_filme(filmes, codigo):
    for filme in filmes:
        if filme["codigo"] == codigo:
            return filme
    return None




#Responsável: Ana Gabriela 
def ler_inteiro(mensagem, minimo, maximo):
    while True:
        entrada = input(mensagem).strip()

        if entrada.isdigit():
            numero = int(entrada)

            if minimo <= numero <= maximo:
                return numero
            else:
                print(f"Digite um número entre {minimo} e {maximo}.")
        else:
            print("Entrada inválida! Digite um número inteiro.")

#Reponsável: Ana Gabriela
def cadastrar_filme(filmes):
    print("\n===== CADASTRAR FILME =====")

    while True:
        codigo = ler_inteiro("Código do filme: ", 1, 999999)

        if buscar_filme(filmes, codigo) is None:
            break
        print("Esse código já está cadastrado.  ")

    while True:
        titulo = input("Título do filme: ").strip()

        if titulo:
            break
        print("O título não pode ficar vazio.")

    genero = input("Gênero do filme: ").strip()

    print("Classificações disponíveis: ", CLASSIFICACOES_VALIDAS)

    while True:
        classificacao = ler_inteiro("Classificação indicativa: ", 0, 18)

        if classificacao in CLASSIFICACOES_VALIDAS:
            break
        print("Classificação inválida.")

    duracao = ler_inteiro(  "Duração em minutos: ", 60, 240)

    quantidade = ler_inteiro("Quantas sessões terá o filme (1 a 4)? ", 1, 4)

    sessoes_lista = []

    for i in range(quantidade):
        horario = input(f"Horário da sessão {i+1}:").strip()

        sessoes_lista.append(horario)

    sessoes = tuple(sessoes_lista)

    ocupados = {}

    for horario in sessoes:
        ocupados[horario] = set()

    novo_filme = {
        "codigo": codigo,
        "titulo": titulo,
        "genero": genero,
        "classificacao": classificacao,
        "duracao": duracao,
        "sessoes": sessoes,
        "ocupados": ocupados
    }

    filmes.append(novo_filme)

    print("\nFilme cadastrado com sucesso!")

# Responsável: Ana Gabriela
def calcular_preco(preco_base, tipo, promocional):
    valor = preco_base

    if tipo == "meia":
        valor = valor * 0.50

    if promocional:
        valor = valor * 0.75

    return valor

#Responsável: Ana Gabriela

def vender_ingresso(filmes, vendas, promocional):
    print("\n===== VENDA DE INGRESSO =====")

    codigo = ler_inteiro("Código do filme: ", 1, 999999)

    filme = buscar_filme(filmes, codigo)

    if filme is None:
        print("Filme não encontrado.")
        return
    
    print("\nSessões disponíveis:")

    contador = 1

    for horario in filme["sessoes"]:
        print(f"{contador} - {horario}")
        contador += 1

    escolha = ler_inteiro(
        "Escolha a sessão: ", 1, len(filme["sessoes"])
    )

    sessao = filme["sessoes"][escolha - 1]

    ocupados = filme["ocupados"][sessao]

    if len(ocupados) >= CAPACIDADE:
        print("Sessão lotada.")
        return

    idade = ler_inteiro("Idade do cliente: ", 0, 120)

    if not validar_idade(idade, filme["classificacao"]):
        print(
            f"Venda bloqueada: filme para maiores de "
            f"{filme['classificacao']} anos"
        )
        return

    while True:
        preferencial = input(
            "Cliente preferencial? (S/N): "
        ).strip().upper()

        if preferencial in ("S", "N"):
            break

        print("Digite S ou N.")

    assentos_livres = [
        assento
        for assento in range(1, CAPACIDADE + 1)
        if assento not in ocupados
    ]

    print("\nAssentos livres:")
    print(assentos_livres)

    while True:
        assento = ler_inteiro(
            "Número do assento: ", 1, CAPACIDADE
        )

        if assento in ocupados:
            print("Esse assento já está ocupado.")
            continue

        if assento <= 5 and preferencial == "N":
            print(
                "Assentos de 1 a 5 são reservados "
                "para clientes preferenciais."
            )
            continue

        break

    while True:
        tipo = input(
            "Tipo de ingresso (I - Inteira / M - Meia): "
        ).strip().upper()

        if tipo in ("I", "M"):
            break

        print("Opção inválida.")

    if tipo == "M":
        tipo_ingresso = "meia"
    else:
        tipo_ingresso = "inteira"

    valor = calcular_preco(
        PRECO_INTEIRA,
        tipo=tipo_ingresso,
        promocional=promocional
    )

    if vendas:
        novo_id = max(venda["id"] for venda in vendas) + 1
    else:
        novo_id = 1

    ocupados.add(assento)

    venda = {
        "id": novo_id,
        "codigo_filme": filme["codigo"],
        "titulo": filme["titulo"],
        "sessao": sessao,
        "assento": assento,
        "tipo": tipo_ingresso,
        "valor": valor
    }
    
    vendas.append(venda)
    
    print("\n===== COMPROVANTE DE VENDA =====")
    print("ID:", venda["id"])
    print("Código do filme:", venda["codigo_filme"])
    print("Filme:", venda["titulo"])
    print("Sessão:", venda["sessao"])
    print("Assento:", venda["assento"])

    if venda["tipo"] == "meia":
        print("Tipo: Meia")
    else:
        print("Tipo: Inteira")

    print(f"Valor: R$ {venda['valor']:.2f}")
    print("================================")

#Responsável: Ana Gabriela

def gerar_relatorio(filmes, vendas):
    print("\n===== RELATÓRIO DA BILHETERIA =====")

    total_arrecadado = sum(
        [venda["valor"] for venda in vendas]
    )

    inteiras = sum(
        [1 for venda in vendas
        if venda["tipo"] == "inteira"]
    )

    meias = sum(
       [1 for venda in vendas
        if venda["tipo"] == "meia"]
    )

    print("\n--- Arrecadação ---")
    print("Ingressos vendidos:", len(vendas))
    print("Ingressos inteiros:", inteiras)
    print("Meias-entradas:", meias)
    print(f"Total arrecadado: R$ {total_arrecadado:.2f}")

    if not vendas:
        print("\nAinda não existem vendas registradas.")

    contagem_filmes = {}

    for filme in filmes:
        contagem_filmes[filme["titulo"]] = 0

    for venda in vendas:
        titulo = venda["titulo"]
        contagem_filmes[titulo] += 1

    print("\n--- Ingressos por filme ---")

    for titulo, quantidade in contagem_filmes.items():
        print(f"{titulo}: {quantidade} ingresso(s)")

    if vendas:
        mais_vendido = max(
            contagem_filmes,
            key=contagem_filmes.get
        )

        print("\nFilme com mais ingressos vendidos:")
        print(mais_vendido)
        print(
            "Quantidade:",
            contagem_filmes[mais_vendido]
        )

    print("\n--- Taxa de ocupação ---")

    for filme in filmes:
        print(f"\nFilme: {filme['titulo']}")

        for sessao in filme["sessoes"]:
            ocupados = len(filme["ocupados"][sessao])

            taxa = (ocupados / CAPACIDADE) * 100

            print(
                f"Sessão {sessao}: "
                f"{ocupados}/{CAPACIDADE} lugares "
                f"({taxa:.2f}%)"
            )

    generos = set()

    for filme in filmes:
        generos.add(filme["genero"])

    generos_ordenados = sorted(generos)

    print("\n--- Gêneros em cartaz ---")

    for genero in generos_ordenados:
        print(genero)

    print("\n--- Simulação de reajuste de 10% ---")

    valores_reajustados = list(
        map(
            lambda venda: venda["valor"] * 1.10,
            vendas
        )
    )

    if valores_reajustados:
        i = 1
        for valor in valores_reajustados:
            print(f"Venda {i}: R$ {valor:.2f}")
            i += 1
    else:
        print("Não existem vendas para simular o reajuste.")

    print("\n===================================")


#Responsável: Nicolas Diogenes
def validar_idade(idade, classificacao):
    if idade >= classificacao:
        return True
    return False

#Responsável: Nicolas Diogenes
#Laura, quando for usar a função de validade idade, usa essa parte de baixo!! E apaga depois que levar pro teu if pra n ficar no menu
idade = int(input("Insira a sua idade: "))
codigo = int(input("Código do filme: "))
filme = buscar_filme(filmes, codigo)

if filme is None:
    print("Filme não encontrado.")
elif validar_idade(idade,filme["classificacao"]):
    print("Pode assistir.")
else:
    print("Não pode assistir.")



    #Loop do menu
#Responsável: Laura Rezende
while True:
    exibir_menu()
    opcao = input("Escolha uma opção: ").strip()
    if opcao == "1":
        listar_filmes(filmes)
    elif opcao == "2":
        cadastrar_filme(filmes)
    elif opcao == "3":
        remover_filme(filmes)
    elif opcao == "4":
        genero = input("Gênero: ")
        encontrados = filmes_por_genero(filmes, genero)
        if len(encontrados) == 0:
            print("Nenhum filme encontrado.")
        else:
            for filme in encontrados:
                print(f"{filme['codigo']} - {filme['titulo']} | {filme['genero']}")
    elif opcao == "5":
        if promocional is None:
            while True:
                resposta = input("Hoje é Terça-Feira? (S/N): ").upper()
                if resposta == "S":
                    promocional = True
                    break
                elif resposta == "N":
                    promocional = False
                    break
                else:
                    print(f"Opção inválida, tente novamente!")
        vender_ingresso(filmes, vendas, promocional)
    elif opcao == "6":
        cancelar_venda(filmes, vendas)
    elif opcao == "7":
        gerar_relatorio(filmes, vendas)
    elif opcao == "0":
        print("Agradecemos pela preferência, até logo!")
        break
    else:
        print("Opção inválida.")