# Sistema de gerenciamento de livros em python
Pequeno sistema de gerenciamento de livros em python

Explicação do código
Comecei importando o módulo matplotlib.pyplot com o apelido plt, que é a biblioteca usada para construir gráficos em Python. Depois, criei a classe livro, que serve de molde para os livros do catálogo, e quatro funções: adicionar, listar e buscar livros, além de uma função especial para exibir cada livro como texto. Por fim, adicionei oito livros, listei o catálogo e construí um gráfico de barras. O programa ficou organizado em 9 seções:

Seção 1: importação do módulo de gráfico. import matplotlib.pyplot as plt carrega a biblioteca que será usada no final para desenhar o gráfico de estoque.

Seção 2: classe e construtor. Declarei a classe livro com o método __init__, o construtor, que é chamado automaticamente sempre que um objeto é criado. Ele recebe cinco parâmetros (título, preço, autor, gênero e estoque) e guarda cada um como atributo do objeto por meio de self. O self representa o próprio livro que está sendo criado.

Seção 3: método __str__. Defini como o livro aparece quando é impresso com print(). Em vez de mostrar um endereço de memória, ele retorna um texto formatado (f-string) com todos os dados do livro.

Seção 4: função para adicionar livro. Criei duas listas vazias, catalogo (que guarda os objetos livro) e generos (que guarda os gêneros). A função adicionar_livro() cria um objeto da classe com os dados recebidos, adiciona ele ao catálogo com append(), guarda o gênero na lista de gêneros e imprime uma mensagem de confirmação.

Seção 5: função para listar o catálogo. listar_catalogo() imprime um cabeçalho e percorre a lista catalogo com um laço for, imprimindo cada livro. Como cada impressão usa o __str__, o resultado sai formatado.

Seção 6: função para buscar livro. buscar_livro() recebe um título e percorre o catálogo comparando o título de cada livro com o informado. Se encontra, imprime o nome e retorna o objeto; se termina o laço sem achar, imprime "Livro não encontrado!" e retorna None.

Seção 7: adição dos livros ao catálogo. Chamei adicionar_livro() oito vezes, cadastrando obras de Machado de Assis, Dostoiévski, Cervantes, Shakespeare, Conan Doyle e Goethe. Em seguida, chamei listar_catalogo() para exibir todos.

Seção 8: soma do estoque por gênero. Importei defaultdict (um dicionário que cria o valor inicial automaticamente, aqui 0 por ser do tipo int). Percorri o catálogo somando o estoque de cada livro na chave do seu gênero. Depois separei o dicionário em duas listas: generos_unicos (as chaves) e contagem (os valores).

Seção 9: gráfico de barras. Defini o tamanho da figura com plt.figure(figsize=(10, 6)), desenhei as barras azuis com plt.bar(), adicionei rótulos dos eixos e título, girei os nomes dos gêneros em 45° com plt.xticks() para não se sobreporem, ajustei as margens com plt.tight_layout() e exibi o gráfico com plt.show().
Pontos para corrigir
