from Graph_SDK.core.graph import Sobybsdotcom


flow = Sobybsdotcom()


def funcaoteste(state):
    """
    Função de exemplo para o nó do grafo. Ela recebe um estado (blessing) e retorna uma atualização desse estado.

    Args:
        state (Dict): O estado atual (blessing) do nó.

    Returns:
        Dict: A atualização do estado (blessing) após a execução da função.
    """
    print("Executando funcaoteste com estado:", state)
    # Simula uma atualização do estado, por exemplo, adicionando um novo valor.
    updated_state = state.copy()
    updated_state["funcaoteste"] = "executada"
    return {"resultado": "Ok!"}

def funcaoteste2(state):
    """
    Outra função de exemplo para o nó do grafo. Ela recebe um estado (blessing) e retorna uma atualização desse estado.

    Args:
        state (Dict): O estado atual (blessing) do nó.

    Returns:
        Dict: A atualização do estado (blessing) após a execução da função.
    """
    print("Executando funcaoteste2 com estado:", state)
    # Simula uma atualização do estado, por exemplo, adicionando um novo valor.
    updated_state = state.copy()
    updated_state["funcaoteste2"] = "executada"
    return {"resultado": "Ok!"}

flow.add_node("Primeira Funçao", funcaoteste)
flow.add_node("Segunda Funçao", funcaoteste2)
flow.connect("Primeira Funçao", "Segunda Funçao")