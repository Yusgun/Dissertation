from graph_loader import generate_graph, compute_layout
from bundling import epb
from visualizer import draw_graph

def main():

    G = generate_graph(20, 0.2)
    pos = compute_layout(G)

    print("Drawing original graph...")
    draw_graph(G, pos)

    print("Running Edge-Path Bundling...")
    control_points = epb(G, pos, k=1.5, d=1)

    print("Drawing bundled graph...")
    draw_graph(G, pos, control_points)

if __name__ == "__main__":
    main()