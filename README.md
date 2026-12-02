# projeto-2up-grupo1
Projeto 2UP - Laboratório de Programação (UNIT-PE) - Grupo 1

# 🎬 CineRecife — Sistema de Gestão de Cinema

Projeto final da disciplina Laboratório de Programação 2026.2 — Profª Rafaella Matos

## Grupo 1

| Integrante | Matrícula | Usuário GitHub | Funções sob sua responsabilidade |
|---|---|---|---|

| Nicolas Diogenes Silva de Oliveira | 255313 | nicolasdiogenes | exibir_menu, buscar_filme, validar_idade, calcular_preco |
|---|---|---|---|

| Ana Gabriela Maria Mendes da Silva | 255259 | Anagmendes | ler_inteiro, cadastrar_filme, vender_ingresso, gerar_relatorio |
|---|---|---|---|

| Laura Luiza Rezende Bezerra | 255173 | lauurezende | listar_filmes, filmes_por_genero, cancelar_venda, menu principal e saída |
|---|---|---|---|

- Líder: Nicolas Diogenes
- Variante (pela matrícula do(a) líder): 2-3 — R$ 32,00, terça-feira, 25%, 50 assentos, Documentário

## Sobre o sistema
O código é um sistema de bilheteria de cinema no terminal, com um menu em loop para listar, cadastrar, remover e buscar filmes por gênero. Ele vende ingressos com validação de idade, assentos preferenciais, meia-entrada e desconto promocional. Também cancela vendas, liberando o assento e devolvendo o valor. O relatório mostra o total arrecadado, os ingressos por filme, o filme mais vendido, a ocupação das sessões e uma simulação de reajuste de 10%.

## Como executar
1. Tenha o Python 3 instalado (ou use o Codespaces / Colab).
2. Baixe o arquivo `cinerecife.py`.
3. No terminal, rode: `python cinerecife.py`

## Funcionalidades
- [ x ] Listar filmes
- [ x ] Cadastrar filme
- [ x ] Remover filme
- [ x ] Buscar por gênero
- [ x ] Vender ingresso
- [ x ] Cancelar venda
- [ x ] Relatório
(Marque com [x] o que funciona. Se algo ficou incompleto, explique aqui.)

## Estruturas de dados utilizadas
- Ana: No cadastro de filmes, utilizamos listas para armazenar os filmes, tuplas para guardar os horários das sessões, sets para controlar os assentos ocupados e dicionários para organizar os dados dos filmes. Na venda de ingressos, usamos listas e dicionários para registrar as vendas. Já no relatório, utilizamos sets para evitar gêneros repetidos e dicionários para contar os ingressos vendidos por filme.

## Como funciona cada parte

Ana Gabriela: A função ler_inteiro serve para receber números inteiros e verificar se eles estão dentro do limite permitido. Usei while para repetir a mensagem até que um número dentro do limite seja digitado e entrada.isdigit() para verificar se o usuário digitou apenas números antes de converter a entrada para inteiro. 
A função cadastrar_filmes serve para adicionar novos filmes ao sistema CineRecife. Ela solicita as informações do filme, como código, título, gênero, classificação indicativa, duração e horários das sessões. Também verifica se os dados estão corretos e se o código já não está sendo utilizado. Depois, organiza essas informações em um dicionário e adiciona o filme à lista de filmes.
A função vender_ingressos permite realizar a venda de ingressos dos filmes disponíveis no sistema. Ela verifica o filme, a sessão, a idade do cliente e os assentos disponíveis. Também calcula o valor do ingresso e registra a venda.
A função calcular_preco serve para calcular o valor final do ingresso. Ela considera o preço inteiro, aplica o desconto de 50% quando o ingresso é meia-entrada e, se for um dia promocional, aplica mais 25% de desconto sobre o valor já calculado.
Já a função gerar_relatorio utiliza os registros das vendas para apresentar informações do cinema, como a quantidade de ingressos vendidos, o total arrecadado, o filme mais vendido e a taxa de ocupação das sessões.

Laura Rezende: A função "listar_filmes" mostra todos os filmes em cartaz(em ordem alfabética, com código, gênero, classificação, duração e assentos livres em cada sessão).
A função "filmes_por_genero" mostra a lista de filmes de um determinado gênero, e não diferencia letras maiúsculas de minúsculas".
A função "cancelar_venda"  cancela uma venda pelo id, liberando o assento e mostrando o valor que deverá ser devolvido.
A função "remover_filme" remove um filme pelo código.

Nicolas Diogenes: A função de mostrar o menu, só imprime o menu com as opções.
A função de buscar o filme, o for percorre a lista e compara o código inserido com os códigos da lista, até encontrar o filme correspondente e retorna com as informações do filme. Os if verificam se o filme realmente existe ou é só um "None".
Por fim, a função de validade idade, compara a idade inserida com a classificação do filme, se ela for maior ou igual do que a classificação, sai True, se for menor, sai False. 

### Nome do integrante — funções: exemplo_1(), exemplo_2()
Ana Gabriela - funções: ler_inteiro(mensagem, minimo, maximo), cadastrar_filme(filmes), vender_ingresso(filmes, vendas, promocional) e gerar_relatorio(filmes, vendas) e calcular_preco(preco_base, tipo="inteira", promocional=False).

Laura Rezende - funções: listar_filmes(filmes), filmes_por_genero(filmes, generos), cancelar_venda(filmes, vendas), remover_filme(filmes).

Nicolas Diogenes - funções: exibir_menu(), buscar_filme(filmes, codigo) e validar_idade(idade, classificacao)


## Exemplo de uso
===== CINERECIFE =====
 1 - Listar filmes em cartaz
 2 - Cadastrar filme
 3 - Remover filme 
 4 - Buscar gênero
 5 - Vender ingresso
 6 - Cancelar venda 
 7 - Relatório da bilheteria
 0 - Sair
Escolha uma opção: 5

===== VENDA DE INGRESSO =====
Código do filme: 105

Sessões disponíveis:
1 - 13:00
2 - 15:30
Escolha a sessão: 2
Idade do cliente: 14
Cliente preferencial? (S/N): n

Assentos livres:
[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50]
Número do assento: 40
Tipo de ingresso (I - Inteira / M - Meia): m

===== COMPROVANTE DE VENDA =====
ID: 3
Código do filme: 105
Filme: O dilema dos apps
Sessão: 15:30
Assento: 40
Tipo: Meia
Valor: R$ 12.00
================================

## Maior dificuldade e como resolvi
- Ana: Minha maior dificuldade foi entender como organizar as informações e fazer as funções trabalharem juntas, principalmente no cadastro de filmes e na venda de ingressos. Consegui resolver pesquisando, estudando os comandos do Python e testando o código aos poucos, até entender como cada parte funcionava.

Laura: Minha maior dificuldade foi para encaixar trechos no lugar certo, e esqueci para que algumas funções eram usadas e como usá-las. Resolvi lendo os materiais e pesquisando.

Nicolas: A minha maior dificuldade foi perceber que na funçao de validação de idade não precisa percorrer a lista, mas sim comparar a idade com a classificação do filme com o código do filme inserido, usando a função de buscar o filme (que é ela quem percorre a lista). Li o notion novamente, e no meio da leitura, eu percebi como que funcionava. 

## Declaração de uso de Inteligência Artificial
Marque UMA opção:

- [ X ] Declaro que NÃO utilizei nenhuma ferramenta de IA neste projeto.
- [ ] Declaro que utilizei IA apenas para os fins permitidos, conforme abaixo:

| Integrante | Ferramenta | Data | Pergunta feita (copie exatamente) | O que fez com a resposta |
|------------|------------|------|-----------------------------------|--------------------------|
|            |            |      |                                   |                          |

Declaramos que todo o código deste repositório foi escrito pelos integrantes do grupo.