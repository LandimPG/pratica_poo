from .livro import Livro
from .emprestimos import Emprestimo
from .usuarios import Usuario

def criar_usuario(nome, id_usuario):
    return Usuario(nome, id_usuario)


def criar_livro(titulo, autor, codigo):
    return Livro(titulo, autor, codigo)


usuario_1 = criar_usuario("Jayr", "123")


livro_1 = criar_livro("Gênesis", "Moisés", "777")

print(f"Estado atual do livro: {livro_1.disponivel}")

def criar_emprestimo(livro_1, usuario_1):

    livro_1.disponivel = False
    return Emprestimo(livro_1, usuario_1)

emprestimo_1 = criar_emprestimo(livro_1, usuario_1)
print(f"Estado atual do livro: {livro_1.disponivel}")

emprestimo_1.devolver()
print(f"Estado atual do livro: {livro_1.disponivel}")
