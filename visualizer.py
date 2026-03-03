import matplotlib.pyplot as plt
import numpy as np


def quad_bezier(p0, p1, p2, n=60):
    """
    Quadratic Bézier curve from p0 to p2 with control point p1.
    """
    t = np.linspace(0, 1, n)

    p0 = np.array(p0, dtype=float)
    p1 = np.array(p1, dtype=float)
    p2 = np.array(p2, dtype=float)

    curve = (1 - t)[:, None] ** 2 * p0 \
            + 2 * (1 - t)[:, None] * t[:, None] * p1 \
            + t[:, None] ** 2 * p2

    return curve[:, 0], curve[:, 1]


def choose_single_control_point(points):
    """
    Choose the control point farthest from the straight line
    between start and end. Produces cleaner single bends.
    """
    if len(points) <= 2:
        return None

    p0 = np.array(points[0])
    p2 = np.array(points[-1])

    line_vec = p2 - p0
    line_len = np.linalg.norm(line_vec)

    if line_len == 0:
        return None

    max_dist = -1
    best_point = None

    for p in points[1:-1]:
        p = np.array(p)
        # Distance from point to line
        dist = np.linalg.norm(np.cross(line_vec, p - p0)) / line_len
        if dist > max_dist:
            max_dist = dist
            best_point = p

    return best_point


def draw_graph(G, pos, control_points=None):
    plt.figure(figsize=(8, 8))

    # ---- Draw nodes (unchanged) ----
    for node, (x, y) in pos.items():
        plt.scatter(x, y, color='black')

    # ---- If no bundling, draw straight edges ----
    if control_points is None:
        for u, v in G.edges():
            plt.plot([pos[u][0], pos[v][0]],
                     [pos[u][1], pos[v][1]],
                     color='gray',
                     alpha=0.6)

    # ---- If bundling exists ----
    else:
        for u, v in G.edges():
            e = tuple(sorted((u, v)))

            # Bundled edge -> draw as navy single-bend curve
            if e in control_points:
                pts = control_points[e]
                p0 = pos[u]
                p2 = pos[v]

                cp = choose_single_control_point(pts)

                if cp is None:
                    # fallback straight
                    plt.plot([p0[0], p2[0]],
                             [p0[1], p2[1]],
                             color='gray',
                             alpha=0.6)
                else:
                    xs, ys = quad_bezier(p0, cp, p2, n=60)
                    plt.plot(xs, ys,
                             color='navy',
                             linewidth=1.8,
                             alpha=0.85)

            # Not bundled -> keep straight default grey
            else:
                plt.plot([pos[u][0], pos[v][0]],
                         [pos[u][1], pos[v][1]],
                         color='gray',
                         alpha=0.5)

    plt.axis('off')
    plt.show()