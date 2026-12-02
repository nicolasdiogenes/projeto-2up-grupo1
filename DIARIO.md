# Diário de desenvolvimento — CineRecife

## 26/11 — 9h30 — Nicolas Diogenes
- O que fiz: montei a base do código, separei com o resto do grupo as funções em que cada um será responsável e iníciei a função de mostrar o menu. 
- Erro ou dificuldade: nenhuma 
- Como resolvi: -- -- 
- Próximo passo: organizar o repositório.

## 26/11 — 21h50 — Nicolas Diogenes
- O que fiz: enviei os convites de colaboradores. 
- Erro ou dificuldade: nenhum 
- Como resolvi: 
- Próximo passo: clonar o repositório no vscode.

## 27/11 — 20h40 — Nicolas Diogenes
- O que fiz: adicionei o arquivo do diário (tinha esquecido rs), comecei a testar a função de mostrar o menu e criei a função de buscar_filme(filmes,codigo)
- Erro ou dificuldade: percorrer a lista de dicionários 
- Como resolvi: eu tinha esquecido de criar a varável "filme" que guarda o item da lista
- Próximo passo: criar função validar_idade(idade, classificacao).

## 28/11 - 10:27 - Ana Gabriela
- O que fiz: clonei o repositório na minha máquina e dei git pull para poder iniciar minhas alterações.
- próximo passo: organizar e criar minhas funções.

## 28/11 - 12:05 - Ana Gabriela
- O que fiz: Criei a função ler_inteiro(mensagem, minimo, maximo), responsável por receber números inteiros dentro de um intervalo definido. Também desenvolvi as funções cadastrar_filme(filmes), para cadastrar filmes e suas sessões; vender_ingresso(filmes, vendas, promocional), para realizar as vendas e verificar a disponibilidade dos assentos; e gerar_relatorio(filmes, vendas), para apresentar os resultados das vendas e outras informações do cinema.
- Erro ou dificuldade: Tive dificuldade em montar os laços de repetição, organizar as informações nos dicionários e fazer todas as verificações necessárias durante o cadastro e a venda de ingressos. Também tive dificuldade em organizar os cálculos do relatório.. 
- Como resolvi: Percebi que havia esquecido de utilizar o try para tratar entradas inválidas que não poderiam ser convertidas em números inteiros. Para as outras funções, organizei o código por etapas, utilizei condições e laços de repetição e testei cada parte para entender melhor seu funcionamento e corrigir os erros encontrados.

## 28/11 - 12:14 - Ana Gabriela
- O que fiz: Escolhi fazer a função calcular_preco também, para calcular o valor final dos ingressos, considerando o tipo de ingresso (inteira ou meia-entrada) e o desconto aplicado em dias promocionais.
- Erro ou dificuldade: Tive dificuldade porque a função estava sendo chamada na venda de ingressos, mas ainda não havia sido criada.
- Como resolvi: Criei a função separadamente, utilizando condições if para verificar o tipo de ingresso e se o dia era promocional. Depois, retornei o valor final para ser utilizado na função de venda.


## 28/11 — 12h40 — Nicolas Diogenes
- O que fiz: criei e testei a função validar_idade(idade,filme). 
- Erro ou dificuldade: de alguma forma, achei que funcionava da mesma forma que a função de buscar filmes e comcei usando um for pra percorrer, mas não era assim. 
- Como resolvi: vi que dava uns erros e reli o notion, daí que eu percebi que a função usava apenas um if pra comparar, sem percorrer a lista. 

## 29/11 - 12h48 - Ana Gabriela
- o que fiz: alterei o código para corrigir erros em minhas funções.
- erro ou dificuldade: inconsistência em atender alguns requisitos.
- como resolvi: li os requisitos e fiz as alterações necessárias.

## 29/11 - 15h20 - Laura Rezende
- o que eu fiz: criei a função listar_filmes(filmes) e ajustei alguns erros que estavam notificados no terminal, também fiz a base do loop do menu.
-erro ou dificuldade: não testei ainda para ver se tinha erro, mas tive um pouco de dificuldade para lembrar de algumas coisas que foram vistas em sala.
-como resolvi: li novamente os materiais postados do teams para relembrar algumas coisas.
-próximo passo: terminar o menu , criar/ ajustar as funções de filme por gênero, remover filme e cancelar venda.

## 29/11 - 20h40 - Laura Rezende
-o que eu fiz: comecei e concluí a função de filtrar filmes por gênero e iniciei a função de cancelar venda
-erro ou dificuldade: -----
-como resolvi: -----
-próximo passo: continuar e finalizar a função de cancelar vendas, iniciar a função de remover filme e finalizar o loop do menu.

## 02/12 - 13h55 - Laura Rezende
-o que eu fiz: concluí a função de cancelar_venda, corrigi indenção do listar_filmes, corrigi erros no filme_por_genero, iniciei e concluí a parte de remover_filmes e mudei a pergunta da opção 5 do menu de lugar(dia promocional), pois antes estava aparecendo antes do menu.
-erro ou dificuldade: testei as funções e vi que a peergunta sobre promocional aparecia antes de tudo. Senti um pouco de difiucldade em entender algumas funções.
-como resolvi: revisei o código e identiquei onde a pergunta deveria estar no menu, e revisei os materiais postados no teams para sanar as dúvidas que tinha sobre as funções.

## 02/12 - 18:12 - Ana Gabriela
-O que fiz: Corrigi a função vender_ingresso pois havia esquecido de chamar a função validar_idade.
-erro ou dificuldade: Passou batido a função validar_idade dentro de vender_ingresso e eu não tinha visto.
-como resolvi: fiz a troca como necessário.

## 02/12 - 13h - Nicolas Diogenes 
-O que fiz: identifiquei os erros para que o pessoal corrigisse.
-erro ou dificuldade: --
-como resolvi: lendo os commits no github.

## 02/12 - 19h17h - Nicolas Diogenes 
-O que fiz: excluí o bloco de teste do validar idade, fiz os testei finais e adicionei as últimas informações no ReadMe.
-erro ou dificuldade: --
-como resolvi: --

