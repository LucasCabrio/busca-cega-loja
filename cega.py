class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


def depth_limited_search(node, target, depth, level=0):
    if node is None:
        return False

    print("  " * level + f"Visitando: {node.data} | Profundidade restante: {depth}")

    if node.data == target:
        print("  " * level + f"Elemento '{target}' encontrado.")
        return True

    if depth <= 0:
        print("  " * level + f"Limite de profundidade atingido em '{node.data}'.")
        return False

    if depth_limited_search(node.left, target, depth - 1, level + 1):
        return True

    if depth_limited_search(node.right, target, depth - 1, level + 1):
        return True

    return False


def create_store_tree():
    root = Node("Loja")

    root.left = Node("Eletrônicos")
    root.right = Node("Roupas")

    root.left.left = Node("Celulares")
    root.left.right = Node("Notebooks")

    root.right.left = Node("Masculino")
    root.right.right = Node("Feminino")

    return root


def main():
    root = create_store_tree()

    target = "Notebooks"
    max_depth = 2

    print(f"Busca em profundidade limitada para '{target}':\n")

    if not depth_limited_search(root, target, max_depth):
        print(f"\nElemento '{target}' NÃO encontrado dentro do limite de profundidade.")


if __name__ == "__main__":
    main()