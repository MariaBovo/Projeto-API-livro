import requests
from typing import Optional, Dict, List

class LivrosAPIClient:
    def __init__(self, base_url: str = "http://localhost:11000"):
        self.endpoint = f"{base_url}/livros"

    def _request(self, method: str, path: str = "", json: Optional[Dict] = None):
        try:
            url = f"{self.endpoint}{path}"
            response = requests.request(method, url, json=json)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"Erro: {e}")
            return None

    def obter_todos_livros(self):
        return self._request("GET")

    def obter_livro_por_id(self, livro_id: int):
        return self._request("GET", f"/{livro_id}")

    def criar_livro(self, titulo: str, autor: str, livro_id: int):
        return self._request("POST", json={'id': livro_id, 'título': titulo, 'autor': autor})

    def editar_livro(self, livro_id: int, titulo: str = None, autor: str = None):
        dados = {k: v for k, v in {'título': titulo, 'autor': autor}.items() if v}
        return self._request("PUT", f"/{livro_id}", json=dados)

    def excluir_livro(self, livro_id: int):
        return self._request("DELETE", f"/{livro_id}")


def exibir_menu():
    print("\n" + "=" * 50)
    print("GERENCIAMENTO DE LIVROS")
    print("=" * 50)
    print("1. Listar | 2. Buscar | 3. Adicionar | 4. Editar | 5. Excluir | 0. Sair")
    print("=" * 50)


def exibir_livros(livros: List[Dict]):
    if not livros:
        print("\nNenhum livro encontrado.")
        return
    print("\n" + "-" * 50)
    for livro in livros:
        print(f"ID: {livro.get('id')} | Título: {livro.get('título')} | Autor: {livro.get('autor')}")
        print("-" * 50)


def listar_todos(cliente):
    livros = cliente.obter_todos_livros()
    if livros:
        exibir_livros(livros)


def buscar_por_id(cliente):
    try:
        livro = cliente.obter_livro_por_id(int(input("\nID: ")))
        if livro:
            exibir_livros([livro])
    except ValueError:
        print("ID inválido!")


def adicionar_livro(cliente):
    try:
        resultado = cliente.criar_livro(
            input("Título: "),
            input("Autor: "),
            int(input("ID: "))
        )
        if resultado:
            print("\nAdicionado!")
            exibir_livros(resultado)
    except ValueError:
        print("ID inválido!")


def editar_livro_menu(cliente):
    try:
        resultado = cliente.editar_livro(
            int(input("\nID: ")),
            input("Novo título (Enter=manter): ") or None,
            input("Novo autor (Enter=manter): ") or None
        )
        if resultado:
            print("\nEditado!")
            exibir_livros([resultado])
    except ValueError:
        print("ID inválido!")


def excluir_livro_menu(cliente):
    try:
        livro_id = int(input("\nID: "))
        if input(f"Excluir {livro_id}? (s/n): ").lower() == 's':
            resultado = cliente.excluir_livro(livro_id)
            if resultado is not None:
                print("\nExcluído!")
                exibir_livros(resultado)
    except ValueError:
        print("ID inválido!")


def main():
    cliente = LivrosAPIClient()
    acoes = {
        "1": listar_todos,
        "2": buscar_por_id,
        "3": adicionar_livro,
        "4": editar_livro_menu,
        "5": excluir_livro_menu
    }

    while True:
        exibir_menu()
        opcao = input("\nOpção: ").strip()
        if opcao == "0":
            print("\nEncerrando!")
            break
        if opcao in acoes:
            acoes[opcao](cliente)
        else:
            print("Inválido!")


if __name__ == "__main__":
    main()