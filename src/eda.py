import matplotlib.pyplot as plt


def plot_line(df, x, y, title, ylabel):

    plt.figure(figsize=(8,5))

    plt.plot(
        df[x],
        df[y],
        marker="o"
    )

    plt.title(title)

    plt.xlabel("Year")

    plt.ylabel(ylabel)

    plt.grid(alpha=.3)

    plt.show()