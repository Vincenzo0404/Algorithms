import random

import matplotlib

matplotlib.use("TkAgg")  # oppure 'Qt5Agg' se hai PyQt5 installato
import matplotlib.pyplot as plt
import networkx as nx


class UndirectedGraph(nx.Graph):
    def __init__(self, num_nodes=5, edge_prob=0.3, seed=None, weighted: bool = False):
        super().__init__()
        random.seed(seed)
        g = nx.gnp_random_graph(num_nodes, edge_prob, seed=seed, directed=False)
        self.add_nodes_from(g.nodes)
        if weighted:
            for u, v in g.edges:
                weight = random.randint(1, 10)  # peso casuale >= 1
                self.add_edge(u, v, weight=weight)
        else:
            self.add_edges_from(g.edges)
        self.adjl = {key: list(value) for key, value in self.adj.items()}

    def draw(self):
        plt.figure()
        pos = nx.spring_layout(self)
        nx.draw(
            self,
            pos,
            with_labels=True,
            node_color="lightblue",
            edge_color="gray",
            connectionstyle="arc3,rad=0.2",
        )
        edge_labels = nx.get_edge_attributes(self, "weight")
        nx.draw_networkx_edge_labels(self, pos, edge_labels=edge_labels)
        plt.title("Grafo non diretto")
        plt.show(block=False)
        plt.pause(60000)

    def show(self):
        for node in self.nodes:
            adj = list(self.adj[node])
            print(f"{node}: {adj}")


class DirectedGraph(nx.DiGraph):
    def __init__(self, num_nodes=5, edge_prob=0.3, seed=None, weighted: bool = False):
        super().__init__()
        random.seed(seed)
        g = nx.gnp_random_graph(num_nodes, edge_prob, seed=seed, directed=True)
        self.add_nodes_from(g.nodes)
        if weighted:
            for u, v in g.edges:
                weight = random.randint(1, 10)  # peso casuale >= 1
                self.add_edge(u, v, weight=weight)
        else:
            self.add_edges_from(g.edges)
        self.inl = {node: list(self.predecessors(node)) for node in self.nodes}
        self.ol = {node: list(self.successors(node)) for node in self.nodes}

    def draw(self):
        plt.figure()
        pos = nx.spring_layout(self)
        nx.draw(
            self,
            pos,
            with_labels=True,
            node_color="lightblue",
            edge_color="gray",
            arrows=True,
            connectionstyle="arc3,rad=0.2",
        )
        edge_labels = nx.get_edge_attributes(self, "weight")
        nx.draw_networkx_edge_labels(self, pos, edge_labels=edge_labels)
        plt.title("Grafo diretto")
        plt.show(block=False)
        plt.pause(60000)

    def show(self):
        for node in self.nodes:
            adj = list(self.adj[node])
            print(f"{node}: {adj}")


def Graph(
    num_nodes=5, edge_prob=0.3, directed=False, seed=None, weighted: bool = False
):
    if directed:
        return DirectedGraph(num_nodes, edge_prob, seed, weighted)
    else:
        return UndirectedGraph(num_nodes, edge_prob, seed, weighted)
