import random
import matplotlib.pyplot as plt


THEORETICAL = {
    2: 1/36, 3: 2/36, 4: 3/36, 5: 4/36, 6: 5/36, 7: 6/36,
    8: 5/36, 9: 4/36, 10: 3/36, 11: 2/36, 12: 1/36,
}


def simulate(num_rolls):
    counts = {i: 0 for i in range(2, 13)}
    for _ in range(num_rolls):
        counts[random.randint(1, 6) + random.randint(1, 6)] += 1
    return {s: c / num_rolls for s, c in counts.items()}


def print_table(probs, num_rolls):
    print(f"Симуляція: {num_rolls:,} кидків\n")
    print(f"{'Сума':<6} {'Монте-Карло':>14} {'Теоретична':>14} {'Різниця':>12}")
    print("-" * 48)
    for s in range(2, 13):
        emp = probs[s] * 100
        theo = THEORETICAL[s] * 100
        diff = abs(emp - theo)
        print(f"{s:<6} {emp:>13.2f}% {theo:>13.2f}% {diff:>11.4f}%")


def visualize(probs):
    sums = list(range(2, 13))
    emp = [probs[s] * 100 for s in sums]
    theo = [THEORETICAL[s] * 100 for s in sums]

    x = list(range(len(sums)))
    width = 0.35

    fig, ax = plt.subplots(figsize=(10, 6))
    ax.bar([i - width / 2 for i in x], emp, width, label='Монте-Карло', alpha=0.8)
    ax.bar([i + width / 2 for i in x], theo, width, label='Теоретична', alpha=0.8)
    ax.set_xticks(x)
    ax.set_xticklabels(sums)
    ax.set_xlabel('Сума двох кубиків')
    ax.set_ylabel('Ймовірність (%)')
    ax.set_title('Ймовірності суми двох кубиків')
    ax.legend()
    ax.grid(axis='y', alpha=0.3)
    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    num_rolls = 1_000_000
    probs = simulate(num_rolls)
    print_table(probs, num_rolls)
    visualize(probs)
