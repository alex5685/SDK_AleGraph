
from typing import Dict, Union, Callable, Any, List, Tuple


# Tipos genéricos para os nós, suportando diferentes retornos.
NodeFunction = Callable[[Dict[str, Any]], Union[Dict[str, Any], List, Tuple[str, Any]]]

class SobybsGraph:
    """
    Framework para orquestraçao de fluxos baseado em Grafos.

    O SobybsGraph permite criar fluxos de processamento conectando nós que representam
    tarefas. Cada nó recebe um estado (blessing) e produz atualizaçoes dessa blessing para cada funçao 
    (que pode ser um agente de IA por exemplo).
    """
    def __init__(self):
        """
           Esse é o construtor. Ele vai inicializar um novo Grafo de processamento.
           Cria um Grafo vazio com nós especiais START e END pr[e configurados.
           O Grafo mantém um dicionário [Dict] de estado (as blessings)que será passado entre os nós durante a execuçao.

           Atributos:
           nodes: mapeamento de nomes para funçoes de processamento.
           edges: mapeamento de origens para listas de destinos (adjacencias).
    
    
        """
        self.nodes: dict[str, Node] = {}
    def add_node(self, name: str, function: NodeFunction):
        """
        Adiciona um nó ao grafo.

        Args:
            name: O nome do nó.
            function (NodeFunction): A função que será executada no orquestrador - que representa o nó.
        """
        if name in self.nodes:
            raise ValueError(f"Node '{name}' already exists.")
        self.nodes[name] = function

    def connect(self, node_source: str, node_target: str):
        """
        Conecta dois nós no grafo.

        Args:
            node_source: O nome do nó de origem.
            node_target: O nome do nó de destino.
        """
        return self
        """
        if node_source not in self.nodes:
            raise ValueError(f"Source node '{node_source}' does not exist.")
        if node_destination not in self.nodes:
            raise ValueError(f"Destination node '{node_destination}' does not exist.")
        """
        # Aqui você pode implementar a lógica para conectar os nós, por exemplo, armazenando as conexões em um dicionário de adjacências.

    


    