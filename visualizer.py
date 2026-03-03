import matplotlib.pyplot as plt
import numpy as np


def quad_bezier(p0, p1, p2, n=60):
    """
    Quadratic Bezier curve points from p0 to p2 with control point p1.
    """
    t = np.linspace(0, 1, n)
    p0 = np.array(p0, dtype=float)
    p1 = np.array(p1, dtype=float)
    p2 = np.array(p2, dtype=float)

    curve = (1 - t)[:, None] ** 2 * p0 + 2 * (1 - t)[:, None] * t[:, None] * p1 + t[:, None] ** 2 * p2
    return curve[:, 0], curve[:, 1]


def choose_single_control_point(points):
    """
    points is a list of (x,y) control points from your EPB routing.
    We convert it to ONE bend by picking a representative middle control point.
    """
    if len(points) <= 2:
        return None  # no bend possible
    mid_index = len(points) // 2
    return points[mid_index]


def draw_graph(G, pos, control_points=None):
    plt.figure(figsize=(8, 8))

    # Draw nodes (unchanged)
    for node, (x, y) in pos.items():
        plt.scatter(x, y, color='black')

    if control_points is None:
        # Draw straight edges baseline
        for u, v in G.edges():
            x = [pos[u][0], pos[v][0]]
            y = [pos[u][1], pos[v][1]]
            plt.plot(x, y, color='gray', alpha=0.5)
    else:
        # Draw bundled edges with SINGLE bend (quadratic Bezier)
        for (u, v), pts in control_points.items():
            p0 = pos[u]
            p2 = pos[v]

            cp = choose_single_control_point(pts)

            if cp is None:
                # fallback to straight line
                xs = [p0[0], p2[0]]
                ys = [p0[1], p2[1]]
                plt.plot(xs, ys, color='gray', alpha=0.6)
            else:
                xs, ys = quad_bezier(p0, cp, p2, n=60)
                plt.plot(xs, ys, color='gray', alpha=0.6)

    plt.axis('off')
    plt.show()