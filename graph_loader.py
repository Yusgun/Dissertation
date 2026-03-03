import networkx as nx

def generate_graph(n=20, p=0.2):
    return nx.erdos_renyi_graph(n, p)

def compute_layout(G):
    return nx.spring_layout(G, seed=42)