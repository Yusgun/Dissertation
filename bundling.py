import numpy as np
import networkx as nx

def edge_length(u, v, pos):
    return np.linalg.norm(np.array(pos[u]) - np.array(pos[v]))

def compute_edge_weights(G, pos, d=1):
    weights = {}
    for u, v in G.edges():
        e = tuple(sorted((u, v)))
        weights[e] = edge_length(u, v, pos) ** d
    return weights

def epb(G, pos, k=1.5, d=1):

    weights = compute_edge_weights(G, pos, d)

    for (u, v), w in weights.items():
        G[u][v]['weight'] = w

    sorted_edges = sorted(
        [tuple(sorted(e)) for e in G.edges()],
        key=lambda e: weights[e],
        reverse=True
    )

    lock = {tuple(sorted(e)): False for e in G.edges()}
    skip = {tuple(sorted(e)): False for e in G.edges()}
    control_points = {}

    layout_graph = build_layout_graph(G, pos)

    for e in sorted_edges:
        if lock[e]:
            continue

        skip[e] = True
        s, t = e

        G_temp = layout_graph.copy()

        for edge in list(G_temp.edges()):
            canonical = tuple(sorted(edge))
            if skip.get(canonical, False):
                G_temp.remove_edge(*edge)

        try:
            path = nx.shortest_path(G_temp, s, t, weight='weight')
        except nx.NetworkXNoPath:
            skip[e] = False
            continue

        path_length = sum(
            edge_length(path[i], path[i+1], pos)
            for i in range(len(path)-1)
        )

        original_length = edge_length(s, t, pos)

        if path_length > k * original_length:
            skip[e] = False
            continue

        for i in range(len(path)-1):
            m = tuple(sorted((path[i], path[i+1])))
            lock[m] = True

        control_points[e] = [pos[node] for node in path]

    return control_points

def build_layout_graph(G, pos, k_neighbors=3):
    L = nx.Graph()

    for node in G.nodes():
        L.add_node(node)

    nodes = list(G.nodes())

    for u in nodes:
        distances = []
        for v in nodes:
            if u == v:
                continue
            dist = edge_length(u, v, pos)
            distances.append((v, dist))

        distances.sort(key=lambda x: x[1])
        for v, dist in distances[:k_neighbors]:
            L.add_edge(u, v, weight=dist)

    return L