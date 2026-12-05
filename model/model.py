import networkx as nx
from networkx.algorithms import components

from database.dao import DAO


class Model:
    def __init__(self):
        self.G = nx.Graph()
        self.dizionari_tratti = {}

        self.lista_stazione = []
        self.dizionari_stazione={}




    def build_graph(self, year: int):
        """
        Costruisce il grafo (self.G) delle stazioni considerando solo le tratte
        con campo `anno` <= year passato come argomento.
        Quindi il grafo avrà solo i nodi che appartengono almeno ad una tratta, non tutti quelli disponibili.
        :param year: anno limite fino al quale selezionare le tratte da includere.
        """
        # TODO
        self.lista_tratti=DAO.get_anno(self,year)
        for n in self.lista_tratti:
            self.dizionari_tratti[n.id]=n
        self.lista_stazione=DAO.get_all_train(self)
        for n in self.lista_stazione:
            self.dizionari_stazione[n.id]=n


        self.G.add_nodes_from(self.lista_stazione)
        for m in self.dizionari_tratti:
            tratto = self.dizionari_tratti[m]

            id_s1=self.dizionari_stazione[tratto.id_stazione1]
            id_s2=self.dizionari_stazione[tratto.id_stazione2]

            self.G.add_edge(id_s1,id_s2)

    def get_nodes(self):
        """
        Restituisce la lista delle stazioni presenti nel grafo.
        :return: lista delle stazioni presenti nel grafo.
        """
        # TODO
        return self.G.nodes

    def get_num_neighbors(self, node):
        """
        Restituisce il grado (numero di vicini diretti) del nodo stazione.
        :param node: una stazione (cioè un nodo del grafo)
        :return: numero di vicini diretti del nodo indicato
        """
        # TODO
        _vicicni=list(self.G.neighbors(self.dizionari_stazione[node.id]))
        if len(_vicicni)>0:
            return len(_vicicni)
        return None

    def get_num_connected_components(self):
        """
        Restituisce il numero di componenti connesse del grafo.
        :return: numero di componenti connesse
        """
        # TODO

        n = nx.connected_components(self.G)

        components=[m for m in n if len(m)>1]
        return len(components)
    def get_reachable(self, start):
        """
        Deve eseguire almeno 2 delle 3 tecniche indicate nella traccia:
        * Metodi NetworkX: `dfs_tree()`, `bfs_tree()`
        * Algoritmo ricorsivo DFS
        * Algoritmo iterativo
        per ottenere l'elenco di stazioni raggiungibili da `start` e deve restituire uno degli elenchi calcolati.
        :param start: nodo di partenza, da non considerare nell'elenco da restituire.

        ESEMPIO
        a = self.get_reachable_bfs_tree(start)
        b = self.get_reachable_iterative(start)
        b = self.get_reachable_recursive(start)

        return a
        """
        albero = nx.bfs_tree(self.G,start) #Questo mi restituisce un grafo ad albero

        albero_filtrato_lista= [w for w in albero if w!=start]
        return albero_filtrato_lista


        # TODO
