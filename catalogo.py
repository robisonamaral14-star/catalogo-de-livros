
class No:
    def __init__(self, codigo, titulo):
        self.codigo = codigo
        self.titulo = titulo
        self.esquerda = None
        self.direita = None


class ArvoreLivros:
    def __init__(self):
        self.raiz = None

    def inserir(self, codigo, titulo):
        if self.raiz is None:
            self.raiz = No(codigo, titulo)
            return True

        atual = self.raiz

        while True:
            if codigo == atual.codigo:
                return False

            if codigo < atual.codigo:
                if atual.esquerda is None:
                    atual.esquerda = No(codigo, titulo)
                    return True
                atual = atual.esquerda
            else:
                if atual.direita is None:
                    atual.direita = No(codigo, titulo)
                    return True
                atual = atual.direita

    def buscar(self, codigo):
        atual = self.raiz

        while atual is not None:
            if codigo == atual.codigo:
                return atual
            elif codigo < atual.codigo:
                atual = atual.esquerda
            else:
                atual = atual.direita

        return None

    def listar(self):
        livros = []

        def percorrer(no):
            if no is not None:
                percorrer(no.esquerda)
                livros.append(no)
                percorrer(no.direita)

        percorrer(self.raiz)
        return livros


def ler_codigo(mensagem):
    while True:
        try:
            codigo = int(input(mensagem))
            if codigo > 0:
                return codigo
            print("O código deve ser maior que zero.")
        except ValueError:
            print("Digite um número inteiro válido.")


def cadastrar_livro(arvore):
    codigo = ler_codigo("Código do livro: ")
    titulo = input("Título do livro: ").strip()

    if not titulo:
        print("O título não pode ficar vazio.")
        return

    if arvore.inserir(codigo, titulo):
        print("Livro cadastrado com sucesso.")
    else:
        print("Já existe um livro com esse código.")


def buscar_livro(arvore):
    codigo = ler_codigo("Código para buscar: ")
    livro = arvore.buscar(codigo)

    if livro is None:
        print("Livro não encontrado.")
    else:
        print(f"Código: {livro.codigo} | Título: {livro.titulo}")


def listar_livros(arvore):
    livros = arvore.listar()

    if not livros:
        print("Não há livros cadastrados.")
        return

    print("\nLivros cadastrados, em ordem de código:")
    for livro in livros:
        print(f"Código: {livro.codigo} | Título: {livro.titulo}")


def main():
    arvore = ArvoreLivros()

    while True:
        print("\n=== Catálogo de livros ===")
        print("1. Cadastrar livro")
        print("2. Buscar livro")
        print("3. Listar livros")
        print("0. Sair")

        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            cadastrar_livro(arvore)
        elif opcao == "2":
            buscar_livro(arvore)
        elif opcao == "3":
            listar_livros(arvore)
        elif opcao == "0":
            print("Programa encerrado.")
            break
        else:
            print("Opção inválida. Escolha 1, 2, 3 ou 0.")


if __name__ == "__main__":
    main()
