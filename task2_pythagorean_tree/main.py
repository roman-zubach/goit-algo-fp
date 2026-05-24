import math
import matplotlib.pyplot as plt
import matplotlib.patches as patches


def draw_tree(ax, branch_length, angle, depth, x, y, direction):
    if depth == 0:
        return

    end_x = x + branch_length * math.cos(math.radians(direction))
    end_y = y + branch_length * math.sin(math.radians(direction))

    max_depth = depth
    t = 1 - depth / 12
    color = (0.4 + t * 0.4, 0.2 + t * 0.6, 0.1)

    ax.plot([x, end_x], [y, end_y], color=color, linewidth=max(1, depth * 0.8))

    ratio = 0.75
    draw_tree(ax, branch_length * ratio, angle, depth - 1, end_x, end_y, direction + angle)
    draw_tree(ax, branch_length * ratio, angle, depth - 1, end_x, end_y, direction - angle)


if __name__ == "__main__":
    try:
        depth = int(input("Рівень рекурсії (1-15): "))
        depth = max(1, min(15, depth))
    except ValueError:
        depth = 10

    fig, ax = plt.subplots(figsize=(10, 9))
    ax.set_aspect('equal')
    ax.axis('off')
    ax.set_facecolor('white')
    fig.patch.set_facecolor('white')

    draw_tree(ax, 100, 25, depth, 0, -200, 90)

    ax.set_title(f"Дерево Піфагора — рівень {depth}", fontsize=13)
    plt.tight_layout()
    plt.show()
