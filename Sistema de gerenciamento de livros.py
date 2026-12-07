## SISTEMA DE GERENCIAMENTO DE LIVROS

#1. Importando os módulos (todos no topo do arquivo)

import matplotlib.pyplot as plt
from collections import defaultdict

#2. Classe Livro e construtor: chamado quando criamos um objeto Livro

class Livro:
    def __init__(self, titulo, preco, autor, genero, estoque):
        self.titulo = titulo
        self.preco = preco
        self.autor = autor
        self.genero = genero
        self.estoque = estoque

    #3. Definimos como o livro aparece quando é impresso
    # (agora indentado dentro da classe, para o Python usá-lo de fato)
    def __str__(self):
        return (f"Título: {self.titulo} | Preço (R$): {self.preco} | "
                f"Autor: {self.autor} | Gênero: {self.genero} | "
                f"Estoque: {self.estoque}")

#4. função para adicionar um livro ao catálogo

catalogo = []

def adicionar_livro(titulo, preco, autor, genero, estoque):
    novo_livro = Livro(titulo, preco, autor, genero, estoque)
    catalogo.append(novo_livro)
    print(f"Livro '{titulo}' adicionado ao catálogo!")

#5. função para listar o catálogo

def listar_catalogo():
    print("\n--- Catálogo do Sistema de Gerenciamento de Livros ---")
    for item in catalogo:
        print(item)

#6. função para buscar livro no catálogo (ignora maiúsculas/minúsculas)

def buscar_livro(titulo):
    for item in catalogo:
        if item.titulo.lower() == titulo.lower():
            print(f"Livro encontrado: {item.titulo}")
            return item

    print("Livro não encontrado!")
    return None

#7. adicionando livros ao catálogo

adicionar_livro("Dom Casmurro", 100, "Machado de Assis", "Clássicos Brasileiros", 20)
adicionar_livro("Memórias Póstumas de Brás Cubas", 120, "Machado de Assis", "Clássicos Brasileiros", 30)
adicionar_livro("Memórias do Subsolo", 150, "Fiódor Dostoiévski", "Clássicos Russos", 10)
adicionar_livro("Crime e Castigo", 180, "Fiódor Dostoiévski", "Clássicos Russos", 10)
adicionar_livro("Dom Quixote", 80, "Miguel de Cervantes", "Clássicos Espanhóis", 7)
adicionar_livro("Hamlet", 75, "William Shakespeare", "Clássicos Ingleses", 20)
adicionar_livro("Sherlock Holmes: um estudo em vermelho", 60, "Sir Arthur Conan Doyle", "Clássicos Ingleses", 20)
adicionar_livro("Fausto", 160, "Goethe", "Clássicos Alemães", 10)

listar_catalogo()

# Testando a busca (funciona mesmo com letras minúsculas)
print()
buscar_livro("hamlet")
buscar_livro("Livro Inexistente")

#8. Soma da quantidade de livros em estoque por gênero

estoque_por_genero = defaultdict(int)

for item in catalogo:
    estoque_por_genero[item.genero] += item.estoque

generos_unicos = list(estoque_por_genero.keys())
contagem = list(estoque_por_genero.values())

#9. Construção do gráfico de livros em estoque por categoria

plt.figure(figsize=(10, 6))

plt.bar(generos_unicos, contagem, color="royalblue")

plt.xlabel("Gêneros")
plt.ylabel("Quantidade em Estoque")
plt.title("Estoque de Livros por Categoria")

plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.show()
